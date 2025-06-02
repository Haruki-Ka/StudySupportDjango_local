from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from ..requests.post_knowledge_request import PostKnowledgeRequest
from ..resources.post_knowledge_resource import PostKnowledgeResource
from ..usecases.post_knowledge_usecase import PostKnowledgeUseCase

@csrf_exempt
def post_knowledge(request):
    if request.method == 'POST':
        try:
            # リクエストデータを取得
            data = json.loads(request.body)
            title = data.get('title', '')
            content = data.get('content', '')
            tags = data.get('tags', [])

            # ユースケースを実行
            usecase = PostKnowledgeUseCase()
            post_id = usecase.execute(title, content, tags)

            # レスポンスを返す
            resource = PostKnowledgeResource()
            response = resource.parse_response(post_id)

            return JsonResponse({'response': response}, status=200)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=400)