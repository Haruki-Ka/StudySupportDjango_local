from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import traceback

from ..usecases.handle_slack_event_usecase import HandleSlackEventUseCase
from ..resources.slack_event_resource import SlackEventResource
from ..infrastructure.slack_client import SlackClient


@csrf_exempt
def slack_event(request):
    """Slackイベントエンドポイント - 最小限の責任のみ"""
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request method"}, status=400)

    try:
        # リトライ検出
        if request.headers.get("X-Slack-Retry-Num") is not None:
            print("=== Retry Detected ===", flush=True)
            return JsonResponse({"message": "Retry ignored"}, status=200)

        # ペイロード解析
        payload = json.loads(request.body)

        # 依存性注入
        slack_client = SlackClient()
        usecase = HandleSlackEventUseCase(slack_client)

        # ビジネスロジック実行
        result = usecase.execute(payload)

        # レスポンス生成
        return _generate_response(result)

    except Exception as e:
        print(f"Exception: {str(e)}", flush=True)
        traceback.print_exc()
        return JsonResponse({"error": str(e)}, status=500)


def _generate_response(result: dict) -> JsonResponse:
    """結果に基づいてレスポンスを生成"""
    resource = SlackEventResource()

    if result["type"] == "url_verification":
        return JsonResponse({"challenge": result["challenge"]}, safe=False)
    elif result["type"] in ["ignored", "duplicate"]:
        return JsonResponse({"message": result["message"]}, status=200)
    elif result["type"] == "success":
        return JsonResponse(resource.success(result["post_id"]), status=200)
    elif result["type"] == "error":
        return JsonResponse({"error": result["message"]}, status=400)
    else:
        return JsonResponse({"error": "Unknown result type"}, status=500)
