from ..resources.make_question_resource import MakeQuestionResource
from typing import List, Dict
import openai

class MakeQuestionUseCase:
    def __init__(self, resource: MakeQuestionResource, api_key: str):
        self.resource = resource
        openai.api_key = api_key

    def execute(self, text: str, num_questions: int = 1) -> List[Dict]:
        """
        ChatGPTにテキストを送信し、その内容を元に複数の4択問題を生成する。

        Args:
            text (str): 問題の元となるテキスト。
            num_questions (int): 生成する問題の数。

        Returns:
            List[Dict]: QuestionSetList形式のデータ。
        """
        # ChatGPTに送信するプロンプトを作成
        prompt = (
            f"以下のテキストを元に、{num_questions}つの4択問題を作成してください。\n\n"
            f"テキスト: {text}\n\n"
            "各問題は以下の形式で返してください:\n"
            "[\n"
            "  {\n"
            "    'question': '問題文',\n"
            "    'choices': ['選択肢1', '選択肢2', '選択肢3', '選択肢4'],\n"
            "    'answer': '正解の選択肢',\n"
            "    'explanation': '解説'\n"
            "  },\n"
            "  ...\n"
            "]"
        )

        # ChatGPT APIを呼び出してレスポンスを取得
        response = self.get_response(prompt)

        return response

    def get_response(self, message: str) -> str:
        """
        ChatGPT APIを呼び出してレスポンスを取得する。

        Args:
            message (str): ChatGPTに送信するプロンプト。

        Returns:
            str: ChatGPTのレスポンス。
        """
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": message},
            ]
        )
        return response['choices'][0]['message']['content']