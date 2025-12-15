import json
from typing import Dict, Any, Optional
from knowledge_management.models import SlackEvent
from ..interfaces.slack_client_interface import SlackClientInterface
from .slack_event_usecase import SlackEventUseCase


class HandleSlackEventUseCase:
    def __init__(self, slack_client: SlackClientInterface):
        self.slack_client = slack_client
        self.message_processor = SlackEventUseCase()

    def execute(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Slackイベント全体を処理する"""
        try:
            print("=== Slack Payload ===", flush=True)
            print(json.dumps(payload, indent=2), flush=True)

            # URL検証処理
            if payload.get("type") == "url_verification":
                return {
                    "type": "url_verification",
                    "challenge": payload.get("challenge"),
                }

            # イベント情報抽出
            event = payload.get("event", {})
            event_id = payload.get("event_id")
            event_type = event.get("type")
            bot_id = event.get("bot_id")
            channel = event.get("channel", "")

            print(f"Event ID: {event_id}", flush=True)
            print(f"Event Type: {event_type}", flush=True)
            print(f"Channel: {channel}", flush=True)

            # バリデーション
            validation_result = self._validate_event(
                event, event_id, channel, bot_id, event_type
            )
            if validation_result:
                return validation_result

            # 重複チェック
            if self._is_duplicate_event(event_id):
                print(f"Duplicate event: {event_id} → Ignored", flush=True)
                return {"type": "duplicate", "message": "Duplicate event ignored"}

            # イベント保存
            SlackEvent.objects.create(event_id=event_id)
            print("Event saved", flush=True)

            # メッセージ処理
            print("=== Calling usecase.execute ===", flush=True)
            post_id = self.message_processor.execute(event)

            # 成功通知
            self._send_success_notification(channel)

            return {"type": "success", "post_id": post_id}

        except Exception as e:
            # エラー通知
            self._send_error_notification(channel, str(e))
            raise e

    def _validate_event(
        self,
        event: Dict[str, Any],
        event_id: str,
        channel: str,
        bot_id: str,
        event_type: str,
    ) -> Optional[Dict[str, Any]]:
        """イベントのバリデーション"""
        if not event_id:
            return {"type": "error", "message": "No event_id"}

        if not channel:
            return {"type": "error", "message": "No channel ID"}

        if bot_id:
            print("Bot message → Ignored", flush=True)
            return {"type": "ignored", "message": "Bot message ignored"}

        if event_type != "app_mention":
            print(f"Ignored event type: {event_type}", flush=True)
            return {"type": "ignored", "message": "Event ignored"}

        return None

    def _is_duplicate_event(self, event_id: str) -> bool:
        """重複イベントチェック"""
        return SlackEvent.objects.filter(event_id=event_id).exists()

    def _send_success_notification(self, channel: str):
        """成功通知を送信"""
        response = self.slack_client.post_message(channel, "✅ 投稿成功しました！")
        print("=== Slack Response ===", flush=True)
        print(response, flush=True)

    def _send_error_notification(self, channel: str, error_message: str):
        """エラー通知を送信"""
        if channel:
            response = self.slack_client.post_message(
                channel, f"❌ エラー: {error_message}"
            )
            print(f"Slack Response for error: {response}", flush=True)
