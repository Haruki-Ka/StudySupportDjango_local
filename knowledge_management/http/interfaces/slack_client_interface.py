from abc import ABC, abstractmethod
from typing import Dict, Any


class SlackClientInterface(ABC):
    @abstractmethod
    def post_message(self, channel: str, text: str) -> Dict[str, Any]:
        """Slackにメッセージを投稿する"""
        pass
