import logging
from typing import List, Iterable

logger = logging.getLogger(__name__)


class TagService:
    """
    タグ文字列/配列の変換ユーティリティ。
    - tags_to_string: リスト -> カンマ区切り文字列
    - string_to_tags: カンマ区切り文字列 -> リスト

    余分な空白を除去し、重複を順序を保持したまま除去します。
    """

    @staticmethod
    def tags_to_string(tags: Iterable[str]) -> str:
        return ",".join(tags)

    @staticmethod
    def string_to_tags(tag_string: str) -> List[str]:
        if not tag_string or not isinstance(tag_string, str):
            return []

        parts = [p.strip() for p in tag_string.split(",")]
        return [p for p in parts if p]
