from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from ..requests.make_question_request import MakeQuestionRequest
from ..resources.make_question_resource import MakeQuestionResource
from ..usecases.make_question_usecase import MakeQuestionUseCase

@csrf_exempt
def make_question(request):
    if request.method == 'POST':
        try:
            # リクエストデータを取得
            data: MakeQuestionRequest = json.loads(request.body)
            user_message = data.get('message', '')
            num_questions = data.get('num_questions', '')

            # ユースケースを実行
            resource = MakeQuestionResource()
            usecase = MakeQuestionUseCase(resource, api_key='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')
            question_set_list = usecase.execute(user_message, num_questions)
            # レスポンスをリスト形式に変換して返す
            response = resource.parse_response(question_set_list)

            return JsonResponse({'response': response}, status=200)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=400)