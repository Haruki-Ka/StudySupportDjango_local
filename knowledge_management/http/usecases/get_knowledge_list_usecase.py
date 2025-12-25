from typing import List, Dict, Optional, Tuple
import logging

from ..repositories.get_knowledge_list_repository import GetKnowledgeListRepository


logger = logging.getLogger(__name__)


class GetKnowledgeListUseCase:
    def execute(
        self,
        search_query: str = "",
        tags_filter: Optional[str] = "",
        page: int = 1,
        sort: str = "date",
        user: Optional[object] = None,
    ) -> Tuple[List[Dict], Dict]:
        """
        ナレッジ一覧を取得するビジネスロジック

        Args:
            search_query (str): タイトルや内容による検索キーワード。
            tags_filter (str): タグIDによるフィルタ（カンマ区切りの数値例: "1,2,3"）。
            page (int): ページ番号（1から開始）。
            sort (str): ソート順序。'likes' または 'date'。

        Returns:
            Tuple[List[Dict], Dict]: (ナレッジリスト, ページネーション情報)
        """
        # タグIDをリストに変換（空白を除去し、整数に変換）
        tags_list: List[int] = []
        if tags_filter:
            try:
                tags_list = [
                    int(tag.strip()) for tag in tags_filter.split(",")
                    if tag.strip()
                ]
            except (ValueError, AttributeError) as exc:
                logger.warning(
                    "Invalid tags_filter; defaulting to empty list",
                    exc_info=False,
                    extra={
                        "tags_filter": tags_filter,
                        "error_type": type(exc).__name__,
                    },
                )
                tags_list = []

        # リポジトリから取得
        repository = GetKnowledgeListRepository()
        return repository.get_knowledge_list(
            search_query=search_query,
            tags_list=tags_list,
            page=page,
            sort=sort,
            user=user,
        )
