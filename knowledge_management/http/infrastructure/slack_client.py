import os
from slack_sdk import WebClient
from typing import Dict, Any
from ..interfaces.slack_client_interface import SlackClientInterface


class SlackClient(SlackClientInterface):
    def __init__(self):
        token = os.environ.get("SLACK_BOT_TOKEN")
        self.client = WebClient(token=token)

    def post_message(self, channel: str, text: str) -> Dict[str, Any]:
        """Slackにメッセージを投稿する"""
        return self.client.chat_postMessage(channel=channel, text=text)
