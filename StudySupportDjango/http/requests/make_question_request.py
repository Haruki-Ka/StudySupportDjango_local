from typing import TypedDict

class MakeQuestionRequest(TypedDict):
    message: str
    num_questions: int