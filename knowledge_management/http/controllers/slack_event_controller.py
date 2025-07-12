from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import traceback

from slack_sdk import WebClient

from ..usecases.slack_event_usecase import SlackEventUseCase
from ..resources.slack_event_resource import SlackEventResource
from knowledge_management.models import SlackEvent

# 変更後
import os
SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")
client = WebClient(token=SLACK_BOT_TOKEN)


@csrf_exempt
def slack_event(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request method"}, status=400)

    try:
        if request.headers.get("X-Slack-Retry-Num") is not None:
            print("=== Retry Detected ===", flush=True)
            return JsonResponse({"message": "Retry ignored"}, status=200)

        payload = json.loads(request.body)
        print("=== Slack Payload ===", flush=True)
        print(json.dumps(payload, indent=2), flush=True)

        if payload.get("type") == "url_verification":
            return JsonResponse({"challenge": payload.get("challenge")}, safe=False)

        event = payload.get("event", {})
        event_id = payload.get("event_id")
        event_type = event.get("type")
        bot_id = event.get("bot_id")
        channel = event.get("channel", "")

        print(f"Event ID: {event_id}", flush=True)
        print(f"Event Type: {event_type}", flush=True)
        print(f"Channel: {channel}", flush=True)

        if not event_id:
            return JsonResponse({"error": "No event_id"}, status=400)
        if not channel:
            return JsonResponse({"error": "No channel ID"}, status=400)
        if bot_id:
            print("Bot message → Ignored", flush=True)
            return JsonResponse({"message": "Bot message ignored"}, status=200)
        if event_type != "app_mention":
            print(f"Ignored event type: {event_type}", flush=True)
            return JsonResponse({"message": "Event ignored"}, status=200)
        if SlackEvent.objects.filter(event_id=event_id).exists():
            print(f"Duplicate event: {event_id} → Ignored", flush=True)
            return JsonResponse({"message": "Duplicate event ignored"}, status=200)

        SlackEvent.objects.create(event_id=event_id)
        print("Event saved", flush=True)

        usecase = SlackEventUseCase()
        print("=== Calling usecase.execute ===", flush=True)
        post_id = usecase.execute(event)

        response = client.chat_postMessage(
            channel=channel, text="✅ 投稿成功しました！"
        )
        print("=== Slack Response ===", flush=True)
        print(response, flush=True)

        resource = SlackEventResource()
        return JsonResponse(resource.success(post_id), status=200)

    except Exception as e:
        print(f"Exception: {str(e)}", flush=True)
        traceback.print_exc()

        # ✅ フォーマットエラーを Slack に返す
        if channel:
            response = client.chat_postMessage(channel=channel, text=str(e))
            print(f"Slack Response for error: {response}", flush=True)

        return JsonResponse({"error": str(e)}, status=500)
