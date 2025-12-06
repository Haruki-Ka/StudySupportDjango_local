from typing import List, Dict, Tuple
from knowledge_management.models import Post
from django.db import models
import math


class GetKnowledgeListRepository:
    def __init__(self):
        # バックエンド制御のページサイズ
        self.PAGE_SIZE = 10

    def get_knowledge_list(
        self, search_query: str, tags_list: List[str], page: int = 1
    ) -> Tuple[List[Dict], Dict]:
        """
        ナレッジ一覧を取得し、ページネーション情報と共に返す

        Args:
            search_query: 検索クエリ
            tags_list: タグのリスト（タグIDまたはタグ名）
            page: ページ番号（1から開始）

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
            # 各タグでAND条件でフィルタ（すべてのタグを含む投稿のみ）
            for tag_id_or_name in tags_list:
                # タグIDまたはタグ名でフィルタ
                queryset = queryset.filter(
                    models.Q(tags__icontains=tag_id_or_name)
                )

        queryset = queryset.distinct().order_by("-created_at")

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
                "tags": [tag_id.strip() for tag_id in (p.tags.split(",") if p.tags else [])],
                "created_at": p.created_at.isoformat(),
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
