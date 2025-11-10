from django.utils import timezone
from datetime import datetime, date
from django.db.models import QuerySet, Count, Q
from knowledge_management.http.usecases.auth_usecases import User
from knowledge_management.models import PostActionLog
from ..interfaces.get_dashboard_interface import GetDashboardRepositoryInterface


class GetDashboardRepository(GetDashboardRepositoryInterface):
    def get_action_logs_by_period(
        self, start_date: date, end_date: date, user_id: int = None
    ) -> QuerySet:
        """
        指定期間のアクションログを取得する
        """
        # 開始日時と終了日時を設定
        start_datetime = timezone.make_aware(
            datetime.combine(start_date, datetime.min.time())
        )
        end_datetime = timezone.make_aware(
            datetime.combine(end_date, datetime.max.time())
        )

        # 基本クエリ
        query = PostActionLog.objects.filter(
            created_at__gte=start_datetime, created_at__lte=end_datetime
        )

        # ユーザー指定がある場合
        if user_id:
            query = query.filter(user_id=user_id)

        return query

    def get_daily_action_stats(
        self, start_date: date, end_date: date, user_id: int = None
    ) -> dict:
        """
        日毎のアクション統計を一括取得する（パフォーマンス改善版）
        """
        query = self.get_action_logs_by_period(start_date, end_date, user_id)

        # 日付でグループ化し、アクション別にカウント
        daily_stats = (
            query.extra(select={"date": "DATE(created_at)"})
            .values("date")
            .annotate(
                view_count=Count("id", filter=Q(action="view")),
                create_count=Count("id", filter=Q(action="create")),
                update_count=Count("id", filter=Q(action="update")),
                delete_count=Count("id", filter=Q(action="delete")),
                total_actions=Count("id"),
            )
            .order_by("date")
        )

        # 辞書形式に変換（日付をキーとする）
        stats_dict = {}
        for stat in daily_stats:
            date_str = stat["date"]
            if isinstance(date_str, str):
                # 文字列の場合はそのまま使用
                stats_dict[date_str] = stat
            else:
                # datetimeオブジェクトの場合は文字列に変換
                stats_dict[date_str.strftime("%Y-%m-%d")] = stat

        return stats_dict

    def get_total_action_stats(
        self, start_date: date, end_date: date, user_id: int = None
    ) -> dict:
        """
        期間全体のアクション統計を一括取得する（パフォーマンス改善版）
        """
        query = self.get_action_logs_by_period(start_date, end_date, user_id)

        # 全期間のアクション別統計を一括取得
        total_stats = query.aggregate(
            total_view_count=Count("id", filter=Q(action="view")),
            total_create_count=Count("id", filter=Q(action="create")),
            total_update_count=Count("id", filter=Q(action="update")),
            total_delete_count=Count("id", filter=Q(action="delete")),
            total_actions=Count("id"),
        )

        return total_stats

    def get_user_info(self, user_id):
        """
        ユーザー情報を取得
        """
        if not user_id:
            return None

        try:
            user = User.objects.get(id=user_id)
            return {
                "id": user.id,
                "username": user.username,
                "email": user.email,
            }
        except User.DoesNotExist:
            return None
        except Exception:
            raise
