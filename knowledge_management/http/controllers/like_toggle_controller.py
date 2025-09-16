from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from knowledge_management.http.usecases.like_usecase import LikeUseCase
from knowledge_management.http.repositories.like_repository import LikeRepository

# TODO 認証ができたらここは直す
class MockUser:
    def __init__(self, id, username):
        self.id = id
        self.username = username

@csrf_exempt
def toggle_like(request, post_id):
    if request.method == 'POST':
        try:
            like_repository = LikeRepository()
            use_case = LikeUseCase(like_repository=like_repository)

            # TODO 認証ができたらここは直す
            mock_id = '1'
            mock_user = MockUser(id=1, username='sampleuser')
            liked = use_case.toggle_like(mock_user.id, post_id)

            if liked:
                message = 'いいねをしました'
            else:
                message = 'いいねを取り消しました'

            return JsonResponse({'message': message, 'liked': liked}, status=200)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=400)