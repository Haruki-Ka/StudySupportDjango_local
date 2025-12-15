from abc import ABC, abstractmethod


class LikeInterface(ABC):
    @abstractmethod
    def toggle_like(self, user, post):
        """
        いいねの追加・削除を切り替えます。
        存在すれば削除、なければ作成します。
        """
        pass
