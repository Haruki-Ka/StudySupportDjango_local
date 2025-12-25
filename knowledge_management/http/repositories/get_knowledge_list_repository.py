from typing import List, Dict, Tuple
from knowledge_management.models import Post
from django.db import models
from django.db.models import Count
from django.db.models import OuterRef, Exists
from knowledge_management.models import Like
import math


class GetKnowledgeListRepository:
    def __init__(self):
        # バックエンド制御のページサイズ
        self.PAGE_SIZE = 10

    def get_knowledge_list(
        self, search_query: str, tags_list: List[str], page: int = 1, sort: str = "date", user: object = None
    ) -> Tuple[List[Dict], Dict]:
        """
        ナレッジ一覧を取得し、ページネーション情報と共に返す

        Args:
            search_query: 検索クエリ
            tags_list: タグのリスト
            page: ページ番号（1から開始）
            sort: ソート条件。'likes' または 'date'

        Returns:
            Tuple[List[Dict], Dict]: (ナレッジリスト, ページネーション情報)
        """
        # クエリセット構築
        queryset = Post.objects.all()

        if search_query:
            queryset = queryset.filter(
                models.Q(title__icontains=search_query)
                | models.Q(content__icontains=search_query)
            )

        if tags_list:
            for tag_name in tags_list:
                queryset = queryset.filter(tags__icontains=tag_name)

        # いいね数を常に集計して付与
        queryset = queryset.annotate(like_count=Count("like"))

        if user is not None and getattr(user, "is_authenticated", False):
            like_exists_subquery = Like.objects.filter(post=OuterRef("pk"), user=user)
            queryset = queryset.annotate(liked_by_user=Exists(like_exists_subquery))
        else:
            queryset = queryset.annotate(liked_by_user=models.Value(False, output_field=models.BooleanField()))

        queryset = queryset.distinct()

        # ソート処理
        if sort == "likes":
            queryset = queryset.order_by("-like_count", "-created_at")
        else:
            # デフォルトは投稿日時順
            queryset = queryset.order_by("-created_at")

        # 総件数を取得
        total_count = queryset.count()

        # 総ページ数を計算
        total_pages = math.ceil(total_count / self.PAGE_SIZE) if total_count > 0 else 1

        # ページが範囲外の場合は最後のページに調整
        if page > total_pages:
            page = total_pages
        elif page < 1:
            page = 1

        # オフセットと取得範囲を計算
        offset = (page - 1) * self.PAGE_SIZE
        queryset = queryset[offset:offset + self.PAGE_SIZE]

        # データを変換
        knowledge_list = [
            {
                "id": str(p.id),
                "title": p.title,
                "content": p.content,
                "tags": p.tags.split(",") if p.tags else [],
                "created_at": p.created_at.isoformat(),
                "like_count": int(getattr(p, "like_count", 0)),
                "liked_by_user": bool(getattr(p, "liked_by_user", False)),
            }
            for p in queryset
        ]

        # ページネーション情報
        pagination_info = {
            "total_count": total_count,
            "total_pages": total_pages,
            "current_page": page,
            "page_size": self.PAGE_SIZE,
            "count": len(knowledge_list),
        }

        return knowledge_list, pagination_info
