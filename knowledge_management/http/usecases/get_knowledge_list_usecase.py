from typing import List, Dict, Optional, Tuple

from knowledge_management.http.services.tag_service import TagService
from ..repositories.get_knowledge_list_repository import GetKnowledgeListRepository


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
            tags_filter (str): タグによるフィルタ（カンマ区切りの文字列例: "Python,Django"）。
            page (int): ページ番号（1から開始）。
            sort (str): ソート条件。'likes' または 'date'。

        Returns:
            Tuple[List[Dict], Dict]: (ナレッジリスト, ページネーション情報)
        """
        tags_list = TagService.string_to_tags(tags_filter)

        # リポジトリから取得
        repository = GetKnowledgeListRepository()
        return repository.get_knowledge_list(
            search_query=search_query,
            tags_list=tags_list,
            page=page,
            sort=sort,
            user=user,
        )
