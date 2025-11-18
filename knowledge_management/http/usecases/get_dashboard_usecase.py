from datetime import timedelta
import logging
from dataclasses import dataclass
from typing import Optional, List

from ..repositories.get_dashboard_repository import GetDashboardRepository

logger = logging.getLogger(__name__)
if not logger.handlers:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )


@dataclass
class Period:
    start_date: str
    end_date: str
    days: int


@dataclass
class UserInfo:
    id: Optional[int]
    username: Optional[str]
    email: Optional[str]


@dataclass
class DailyStat:
    date: str
    day_of_week: str
    view_count: int
    create_count: int
    update_count: int
    delete_count: int
    total_actions: int


@dataclass
class TotalStats:
    total_view_count: int
    total_create_count: int
    total_update_count: int
    total_delete_count: int
    total_actions: int


class DashboardResult:
    def __init__(
        self,
        success: bool,
        period: Optional[Period] = None,
        user: Optional[UserInfo] = None,
        daily_stats: Optional[List[DailyStat]] = None,
        total_stats: Optional[TotalStats] = None,
        error: Optional[str] = None,
    ):
        self.success = success
        self.period = period
        self.user = user
        self.daily_stats = daily_stats if daily_stats is not None else []
        self.total_stats = total_stats
        self.error = error

    def is_success(self) -> bool:
        return self.success


class GetDashboardUseCase:
    def __init__(self, repository: GetDashboardRepository = None):
        self.repository = repository or GetDashboardRepository()

    def execute(self, start_date, end_date, user_id=None) -> DashboardResult:
        """
        指定期間のアクションログ統計を取得（パフォーマンス改善版）
        """
        try:
            daily_stats_dict = self.repository.get_daily_action_stats(
                start_date, end_date, user_id
            )
            total_stats_raw = self.repository.get_total_action_stats(
                start_date, end_date, user_id
            )
            daily_stats = self._format_daily_stats(
                daily_stats_dict, start_date, end_date
            )
            user_raw = self.repository.get_user_info(user_id)

            period = Period(
                start_date=start_date.strftime("%Y-%m-%d"),
                end_date=end_date.strftime("%Y-%m-%d"),
                days=(end_date - start_date).days + 1,
            )

            user_info = None
            if user_raw:
                user_info = UserInfo(
                    id=user_raw.get("id"),
                    username=user_raw.get("username"),
                    email=user_raw.get("email"),
                )

            total_stats = TotalStats(
                total_view_count=total_stats_raw.get("total_view_count", 0),
                total_create_count=total_stats_raw.get("total_create_count", 0),
                total_update_count=total_stats_raw.get("total_update_count", 0),
                total_delete_count=total_stats_raw.get("total_delete_count", 0),
                total_actions=total_stats_raw.get("total_actions", 0),
            )

            return DashboardResult(
                success=True,
                period=period,
                user=user_info,
                daily_stats=daily_stats,
                total_stats=total_stats,
            )
        except Exception as e:
            logger.exception("Failed to build dashboard: %s", e)
            return DashboardResult(
                success=False, error="データ取得中にエラーが発生しました。"
            )

    def _format_daily_stats(self, stats_dict, start_date, end_date) -> List[DailyStat]:
        """
        日毎の統計データを整形し、欠損日を0で補完
        """
        daily_stats: List[DailyStat] = []
        current_date = start_date

        while current_date <= end_date:
            date_str = current_date.strftime("%Y-%m-%d")

            if date_str in stats_dict:
                day_stat = stats_dict[date_str]
                view_count = int(day_stat.get("view_count", 0))
                create_count = int(day_stat.get("create_count", 0))
                update_count = int(day_stat.get("update_count", 0))
                delete_count = int(day_stat.get("delete_count", 0))
                total_actions = int(day_stat.get("total_actions", 0))
            else:
                view_count = create_count = update_count = delete_count = (
                    total_actions
                ) = 0

            daily_stats.append(
                DailyStat(
                    date=date_str,
                    day_of_week=current_date.strftime("%A"),
                    view_count=view_count,
                    create_count=create_count,
                    update_count=update_count,
                    delete_count=delete_count,
                    total_actions=total_actions,
                )
            )

            current_date += timedelta(days=1)

        return daily_stats
