from typing import TypedDict, List


class PostKnowledgeRequest(TypedDict):
    title: str
    body: str
    tags: List[int]
