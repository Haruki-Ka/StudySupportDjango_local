import os
import requests
from django.utils import timezone
from knowledge_management.models import Post
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "slackに先週最も見られた記事を通知するバッチ"

    def handle(self):
        self.send_top_articles()

    def send_top_articles(self):
        # 先週の月曜0時〜日曜23:59までの期間を計算
        now = timezone.now()
        start_of_this_week = now - timezone.timedelta(days=now.weekday())
        start_of_this_week = start_of_this_week.replace(hour=0, minute=0, second=0, microsecond=0)
        start_of_last_week = start_of_this_week - timezone.timedelta(days=7)

        top_posts = Post.objects.filter(
            created_at__gte=start_of_last_week,
            created_at__lt=start_of_this_week,
            view_count__gte=1
        ).order_by("-view_count")[:5]

        if not top_posts:
            message = "今週の人気記事はありませんでした。"
        else:
            message = "【今週最も見られた記事TOP5】\n"
            for i, post in enumerate(top_posts, 1):
                message += f"{i}. {post.title}（閲覧数: {post.view_count}）\n"

        self.send_slack_message(message)

    def send_slack_message(self, message: str):
        webhook_url = os.environ.get("SLACK_WEBHOOK_URL")
        if not webhook_url:
            self.stdout.write(self.style.WARNING("SLACK_WEBHOOK_URL is not set"))
            self.stdout.write(message)
            return

        try:
            response = requests.post(webhook_url, json={"text": message})
            if response.status_code == 200:
                self.stdout.write(self.style.SUCCESS("Slack message sent successfully"))
            else:
                self.stdout.write(
                    self.style.ERROR(
                        f"Failed to send Slack message: {response.status_code}"
                    )
                )
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error sending message: {str(e)}"))
