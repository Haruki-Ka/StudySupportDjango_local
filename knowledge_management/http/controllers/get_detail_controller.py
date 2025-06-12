from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from ..resources.get_detail_resource import GetDetailResource
from ..usecases.get_detail_usecase import GetDetailUseCase


@csrf_exempt
def get_detail(request, id):
    if request.method == 'GET':
        try:
            # ユースケースを実行
            usecase = GetDetailUseCase()
            post_detail = usecase.execute(id)

            # レスポンスを返す
            resource = GetDetailResource()
            response = resource.parse_response(post_detail)

            return JsonResponse({'response': response}, status=200)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=400)
