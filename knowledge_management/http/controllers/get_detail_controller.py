from django.http import JsonResponse, Http404
from django.views.decorators.csrf import csrf_exempt
from ..resources.get_detail_resource import GetDetailResource
from ..usecases.get_detail_usecase import GetDetailUseCase


def get_detail(request, post_id):
    if request.method == 'GET':
        try:
            # ユースケースを実行
            usecase = GetDetailUseCase()
            post_detail = usecase.execute(post_id)

            # レスポンスを返す
            resource = GetDetailResource()
            response = resource.parse_response(post_detail)

            return JsonResponse(response, status=200)
        except Http404 as e:
            return JsonResponse({"error": str(e)}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=400)
