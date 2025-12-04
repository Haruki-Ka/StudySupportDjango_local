from django.db import models
from knowledge_management.models import PostActionLog


class PostActionLogRepository:
    @staticmethod
    def get_top_actions(from_date, to_date, actions, limit=3):
        results = {}
        for action in actions:
            top_posts = (
                PostActionLog.objects.filter(action=action, created_at__date__range=(from_date, to_date))
                .values('user_id', 'user__username')
                .annotate(count=models.Count('id'))
                .order_by('-count')[:limit]
            )
            results[action] = list(top_posts)
        return results
