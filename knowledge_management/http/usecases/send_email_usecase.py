# python
import logging
import smtplib
import uuid
from django.conf import settings
from django.core.mail import send_mail
from knowledge_management.http.repositories.post_author_info_repository import (
    PostAuthorIdFetcher, PostAuthorMailAddrFetcher,
)

logger = logging.getLogger(__name__)

ALLOWED_RECIPIENT_DOMAINS = getattr(settings, "ALLOWED_RECIPIENT_DOMAINS", set())


class RecipientNotFoundError(Exception):
    """送信先メールアドレスが取得できなかった場合の例外。"""
    pass


class EmailTemporaryFailure(Exception):
    """外部依存の一時的障害（SMTP など）。"""
    pass


class EmailInvariantViolation(Exception):
    """システム不整合（想定外状態）。"""
    pass


class EmailSendError(Exception):
    """上位に返す共通例外（最終的な汎用ラッパー）"""

    def __init__(self, error_id: str, message: str = "メール送信処理でエラーが発生しました。"):
        self.error_id = error_id
        super().__init__(message)


def validate_recipient(addr: str):
    if not ALLOWED_RECIPIENT_DOMAINS:
        return
    dom = addr.split("@")[-1].lower()
    if dom not in ALLOWED_RECIPIENT_DOMAINS:
        raise EmailInvariantViolation("This recipient domain is not allowed in this environment.")


class SendEmailUseCase:
    def execute(self, post_id, subject, body, *, user=None):
        error_id = str(uuid.uuid4())
        user_id = getattr(user, "id", None)
        try:
            author_id = PostAuthorIdFetcher().get_author_id(post_id)
            to = PostAuthorMailAddrFetcher().get_email_by_id(author_id)
            if not to:
                raise RecipientNotFoundError("送信先メールアドレスが取得できませんでした。")
            validate_recipient(to)
        except Exception as e:
            logger.exception(
                f"email info could not be fetched: {e}",
                extra={"error_id": error_id, "post_id": post_id, "user_id": user_id}
            )
            raise

        try:
            send_mail(
                subject=subject,
                message=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[to],
                fail_silently=False,
            )
        except smtplib.SMTPException:
            # 一時障害
            logger.exception(
                "SMTP failure while sending email",
                extra={"error_id": error_id, "post_id": post_id, "user_id": user_id}
            )
            raise EmailTemporaryFailure() from None
        except Exception:
            # 予期せぬ例外
            logger.exception(
                "Unexpected error in email sending",
                extra={"error_id": error_id, "post_id": post_id, "user_id": user_id}
            )
            raise EmailSendError(error_id)
        else:
            # 成功ログ（INFO で軽めに）
            logger.info(
                "Email sent",
                extra={"error_id": error_id, "post_id": post_id, "user_id": user_id}
            )
            return {"error_id": error_id}
