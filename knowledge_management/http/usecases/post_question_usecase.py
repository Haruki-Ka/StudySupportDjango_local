import logging
from typing import Optional

logger = logging.getLogger(__name__)


class PostQuestionUseCase:
    def __init__(self, repo):
        self.repo = repo

    def execute(self, title: str, body: str, tags: Optional[list[int]], author=None):
        logger.info(
            "PostQuestionUseCase.execute called: repo=%s author_id=%s title_len=%d body_preview=%s tags=%s",
            type(self.repo).__name__,
            getattr(author, "id", None),
            len(title) if title else 0,
            (body or "")[:128].replace("\n", " "),  # 先頭128文字のみ
            tags,
        )

        if not (title and title.strip()) and not (body and body.strip()):
            logger.warning("Validation failed: title and body are both empty")
            raise ValueError("title or body is required")

        try:
            question = self.repo.create(title=title, body=body, tags=tags, author=author)
            logger.info(
                "Question created: id=%s author_id=%s title_len=%d",
                getattr(question, "id", None),
                getattr(author, "id", None),
                len(title) if title else 0,
            )
            return question
        except Exception as exc:
            logger.exception("Failed to create question in repository: %s", exc)
            raise
