from typing import List, Dict, Optional
from ..repositories.get_knowledge_list_repository import GetKnowledgeListRepository


class GetKnowledgeListUseCase:
    def execute(
        self,
        search_query: str = "",
        tags_filter: Optional[str] = "",
        limit: Optional[int] = None,
        offset: int = 0,
    ) -> List[Dict]:
        """
        ナレッジ一覧を取得するビジネスロジック

        Args:
            search_query (str): タイトルや内容による検索キーワード。
            tags_filter (str): タグによるフィルタ（カンマ区切りの文字列例: "Python,Django"）。
            limit (Optional[int]): 最大取得件数。None の場合は全件取得。
            offset (int): データ取得の開始位置（ページング用）。

        Returns:
            List[Dict]: 条件に一致するナレッジのリスト。
        """
        # タグをリストに変換（空白を除去）
        tags_list = (
            [tag.strip() for tag in tags_filter.split(",") if tag.strip()]
            if tags_filter
            else []
        )

        # リポジトリから取得
        repository = GetKnowledgeListRepository()
        return repository.get_knowledge_list(
            search_query=search_query, tags_list=tags_list, limit=limit, offset=offset
        )
