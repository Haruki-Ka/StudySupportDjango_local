import logging

from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.utils.timezone import now, timedelta
from django.conf import settings
from knowledge_management.http.repositories.post_action_repository import PostActionLogRepository
from django.db import connection, close_old_connections

logger = logging.getLogger(__name__)
User = get_user_model()


def send_top_actions_email(user_id):
    close_old_connections()

    try:
        user = User.objects.get(pk=user_id)
        from_date = now().date() - timedelta(days=7)
        to_date = now().date()
        actions = ['view', 'create', 'update', 'delete']

        results = {}

        try:
            results = PostActionLogRepository.get_top_actions(from_date, to_date, actions)
        except Exception as e:
            logger.exception("Failed to fetch top actions for email." + str(e))
            return results

        message = "一週間のアクション上位3件:\n"
        for action, posts in results.items():
            message += f"\n{action.capitalize()}:\n"
            for post in posts:
                message += (
                    f"  - User ID: {post['user_id']}, "
                    f"User Name: {post['user__username']}, "
                    f"Count: {post['count']}\n"
                )
        try:
            send_mail(
                subject="昨日のアクション上位3件",
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
            )
            logger.info(f"Email sent successfully to {user.email}")
        except Exception as e:
            logger.warning("Failed to send email." + str(e))

    except User.DoesNotExist:
        logger.error(f"User with id {user_id} not found.")

    except Exception as e:
        logger.exception(f"Unexpected error in email thread: {e}")

    finally:
        connection.close()
