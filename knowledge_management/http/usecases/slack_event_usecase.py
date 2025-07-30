from ..repositories.post_knowledge_repository import PostKnowledgeRepository
from ..repositories.slack_message_parser import SlackMessageParser


class SlackEventUseCase:
    def __init__(self):
        self.parser = SlackMessageParser()
        self.repository = PostKnowledgeRepository()

    def execute(self, event):
        text = event.get("text", "")

        # ✅ フォーマット例: 「@Demo Bot 〇〇 #タグ」
        if "@" not in text or "#" not in text:
            raise ValueError(
                "⚠️ 正しいフォーマットで入力してください。【入力例】: @Demo Bot 「タイトル」 「コンテンツ」 #タグ1 #タグ2"
            )

        title, content, tags = self.parser.parse(event)
        post_id = self.repository.create_post(title, content, tags)
        return post_id
