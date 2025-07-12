from typing import List, Dict


class GetKnowledgeListResource:
    def parse_response(self, knowledge_list: List[Dict], pagination_info: Dict) -> Dict:
        """
        ナレッジ一覧のレスポンス形式を整形

        Args:
            knowledge_list: ナレッジのリスト
            pagination_info: ページネーション情報

        Returns:
            Dict: 整形されたレスポンス
        """
        if knowledge_list is not None:
            return {
                "success": True,
                "message": "ナレッジ一覧を取得しました。",
                "data": knowledge_list,
                "count": pagination_info["count"],
                "total_count": pagination_info["total_count"],
                "total_pages": pagination_info["total_pages"],
                "current_page": pagination_info["current_page"],
                "page_size": pagination_info["page_size"],
            }
        else:
            return {
                "success": False,
                "message": "ナレッジ一覧の取得に失敗しました。",
                "data": [],
                "count": 0,
                "total_count": 0,
                "total_pages": 1,
                "current_page": 1,
                "page_size": 10,
            }
