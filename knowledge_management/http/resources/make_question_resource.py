from typing import List, Dict


class MakeQuestionResource:
    def parse_response(self, response: str) -> List[Dict]:
        """
        ChatGPTのレスポンスをリスト形式に変換する。

        Args:
            response (str): ChatGPTのレスポンス。

        Returns:
            List[Dict]: QuestionSetList形式のデータ。
        """
        try:
            question_set_list = eval(response)  # ChatGPTのレスポンスをリスト形式に変換
            if not isinstance(question_set_list, list):
                raise ValueError("レスポンスがリスト形式ではありません。")
            return question_set_list
        except Exception as e:
            raise ValueError(f"ChatGPTのレスポンスが不正です: {response}") from e
