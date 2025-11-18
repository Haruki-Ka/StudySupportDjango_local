from abc import ABC, abstractmethod
from django.db.models import QuerySet
from datetime import date


class GetDashboardRepositoryInterface(ABC):
    @abstractmethod
    def get_action_logs_by_period(
        self, start_date: date, end_date: date, user_id: int = None
    ) -> QuerySet:
        """指定期間のアクションログを取得する"""
        pass

    @abstractmethod
    def get_daily_action_stats(
        self, start_date: date, end_date: date, user_id: int = None
    ) -> dict:
        """日毎のアクション統計を一括取得する"""
        pass

    @abstractmethod
    def get_total_action_stats(
        self, start_date: date, end_date: date, user_id: int = None
    ) -> dict:
        """期間全体のアクション統計を一括取得する"""
        pass

    @abstractmethod
    def get_user_info(self, user_id: int):
        """
        ユーザー情報を取得する
        """
        pass
