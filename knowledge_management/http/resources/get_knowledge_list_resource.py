from typing import List, Dict


class GetKnowledgeListResource:
    def parse_response(self, knowledge_list: List[Dict]) -> Dict:
        """
        ナレッジ一覧のレスポンス形式を整形

        Args:
            knowledge_list: ナレッジのリスト

        Returns:
            Dict: 整形されたレスポンス
        """
        if knowledge_list is not None:
            return {
                "success": True,
                "message": "ナレッジ一覧を取得しました。",
                "data": knowledge_list,
                "count": len(knowledge_list),
            }
        else:
            return {
                "success": False,
                "message": "ナレッジ一覧の取得に失敗しました。",
                "data": [],
                "count": 0,
            }
