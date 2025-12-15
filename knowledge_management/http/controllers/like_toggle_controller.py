from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

from knowledge_management.http.repositories.like_repository import LikeRepository
from knowledge_management.http.repositories.post_knowledge_repository import PostKnowledgeRepository
from knowledge_management.http.usecases.like_usecase import LikeUseCase, PostIdNotFoundException


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def toggle_like(request):
    post_id = request.data.get('post_id')
    if not post_id:
        return JsonResponse({'error': "post_id is required"}, status=400)

    like_repository = LikeRepository()
    post_repository = PostKnowledgeRepository()
    use_case = LikeUseCase(
        like_repository=like_repository,
        post_repository=post_repository
    )

    try:
        is_liked = use_case.toggle_like(request.user, post_id)
        message = 'いいねをしました' if is_liked else 'いいねを取り消しました'
        return JsonResponse({'message': message, 'liked': is_liked}, status=200)
    except PostIdNotFoundException:
        return JsonResponse({'error': "post id not found"}, status=404)
    except Exception:
        return JsonResponse({'error': "unexpected error happen"}, status=500)
