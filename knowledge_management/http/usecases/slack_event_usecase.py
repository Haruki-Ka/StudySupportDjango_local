from typing import Iterable

from ..repositories.post_knowledge_repository import PostKnowledgeRepository
from ..repositories.slack_message_parser import SlackMessageParser
from ..services.chroma_service import ChromaService


class SlackEventUseCase:
    def __init__(self):
        self.parser = SlackMessageParser()
        self.repository = PostKnowledgeRepository()
        self.chroma_service = ChromaService()

    def execute(self, event):
        text = event.get("text", "")

        # ✅ フォーマット例: 「@Demo Bot 〇〇 #タグ」
        if "@" not in text or "#" not in text:
            raise ValueError(
                "⚠️ 正しいフォーマットで入力してください。【入力例】: @Demo Bot 「タイトル」 「コンテンツ」 #タグ1 #タグ2"
            )

        title, content, tags = self.parser.parse(event)
        post = self.repository.create_post(None, title, content, tags)
        self.chroma_service.upsert_post_chunks(post)
        return post.id
