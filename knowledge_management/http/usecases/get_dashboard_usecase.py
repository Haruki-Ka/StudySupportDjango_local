from datetime import timedelta
from ..repositories.get_dashboard_repository import GetDashboardRepository


class GetDashboardUseCase:
    def __init__(self, repository: GetDashboardRepository = None):
        self.repository = repository or GetDashboardRepository()

    def execute(self, start_date, end_date, user_id=None):
        """
        指定期間のアクションログ統計を取得（パフォーマンス改善版）
        """
        # 日毎の統計を一括取得
        daily_stats_dict = self.repository.get_daily_action_stats(
            start_date, end_date, user_id
        )

        # 期間全体の統計を一括取得
        total_stats = self.repository.get_total_action_stats(
            start_date, end_date, user_id
        )

        # 日毎の統計を整形（欠損日を補完）
        daily_stats = self._format_daily_stats(daily_stats_dict, start_date, end_date)

        # ユーザー情報
        user_info = self.repository.get_user_info(user_id)

        return {
            "period": {
                "start_date": start_date.strftime("%Y-%m-%d"),
                "end_date": end_date.strftime("%Y-%m-%d"),
                "days": (end_date - start_date).days + 1,
            },
            "user": user_info,
            "daily_stats": daily_stats,
            "total_stats": total_stats,
        }

    def _format_daily_stats(self, stats_dict, start_date, end_date):
        """
        日毎の統計データを整形し、欠損日を0で補完
        """
        daily_stats = []
        current_date = start_date

        while current_date <= end_date:
            date_str = current_date.strftime("%Y-%m-%d")

            # その日の統計がある場合は取得、ない場合は0で初期化
            if date_str in stats_dict:
                day_stat = stats_dict[date_str]
                view_count = day_stat["view_count"]
                create_count = day_stat["create_count"]
                update_count = day_stat["update_count"]
                delete_count = day_stat["delete_count"]
                total_actions = day_stat["total_actions"]
            else:
                view_count = create_count = update_count = delete_count = (
                    total_actions
                ) = 0

            daily_stats.append(
                {
                    "date": date_str,
                    "day_of_week": current_date.strftime("%A"),
                    "view_count": view_count,
                    "create_count": create_count,
                    "update_count": update_count,
                    "delete_count": delete_count,
                    "total_actions": total_actions,
                }
            )

            current_date += timedelta(days=1)

        return daily_stats
