from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.http import JsonResponse

from knowledge_management.http.repositories.post_knowledge_repository import PostKnowledgeRepository
from knowledge_management.http.usecases.like_usecase import LikeUseCase, PostIdNotFoundException
from knowledge_management.http.repositories.like_repository import LikeRepository

# curl -X POST http://127.0.0.1:8000/api/post/032aff2e04a14644a8e064f9ea0644e6/like/
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def toggle_like(request, post_id):
    post_body = request.data.get('post_id')
    print(post_body)

    like_repository = LikeRepository()
    post_repository = PostKnowledgeRepository()
    use_case = LikeUseCase(
        like_repository=like_repository,
        post_repository=post_repository
    )

    try:
        liked = use_case.toggle_like(request.user, post_id)
        message = 'いいねをしました' if liked else 'いいねを取り消しました'
        return JsonResponse({'message': message, 'liked': liked}, status=200)
    except PostIdNotFoundException:
        return JsonResponse({'error': "post id not found"}, status=404)
    except Exception:
        return JsonResponse({'error': "unexpected error happen"}, status=500)
