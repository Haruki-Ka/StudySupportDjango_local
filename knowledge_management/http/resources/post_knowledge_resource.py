from typing import List, Dict
import uuid

class PostKnowledgeResource:
    def parse_response(self, post_id: uuid.UUID) -> Dict:
        """
        post_idの値に応じて成功またはエラーメッセージを返す。

        Args:
            post_id (int): 保存された投稿のID。

        Returns:
            Dict: 成功またはエラーのメッセージを含む辞書。
        """
        if isinstance(post_id, uuid.UUID) and post_id != 0:
            return {"success": True, "message": "投稿が保存されました。", "post_id": post_id}
        else:
            return {"success": False, "message": "DBへの保存に失敗しました。", "post_id": post_id}
