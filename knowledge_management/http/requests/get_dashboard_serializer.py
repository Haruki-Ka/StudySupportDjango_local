from rest_framework import serializers
from datetime import timedelta
from django.utils import timezone


class SendEmailSerializer(serializers.Serializer):
    post_id = serializers.UUIDField()  # 投稿UUID
    subject = serializers.CharField(
        max_length=200
    )  # 最大200文字の文字列かどうかを CharField で検証
    body = serializers.CharField()  # 文字列かどうかを CharField で検証


class GetDashboardSerializer(serializers.Serializer):
    start_date = serializers.DateField(required=False)
    end_date = serializers.DateField(required=False)

    def validate(self, data):
        """
        バリデーション処理
        """
        # デフォルト値設定（直近1週間）
        if "end_date" not in data or data["end_date"] is None:
            data["end_date"] = timezone.now().date()

        if "start_date" not in data or data["start_date"] is None:
            data["start_date"] = data["end_date"] - timedelta(days=6)

        start_date = data["start_date"]
        end_date = data["end_date"]

        # 日付の妥当性チェック
        if start_date > end_date:
            raise serializers.ValidationError(
                "start_dateはend_dateより前の日付である必要があります。"
            )

        # 期間が長すぎる場合の制限（例：90日）
        if (end_date - start_date).days > 90:
            raise serializers.ValidationError("期間は90日以内で指定してください。")

        return data

    def validate_start_date(self, value):
        """
        start_dateの個別バリデーション
        """
        if value and value > timezone.now().date():
            raise serializers.ValidationError(
                "start_dateは現在の日付以前である必要があります。"
            )
        return value

    def validate_end_date(self, value):
        """
        end_dateの個別バリデーション
        """
        if value and value > timezone.now().date():
            raise serializers.ValidationError(
                "end_dateは現在の日付以前である必要があります。"
            )
        return value
