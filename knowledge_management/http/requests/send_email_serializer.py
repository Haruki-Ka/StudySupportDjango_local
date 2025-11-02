from rest_framework import serializers


class SendEmailSerializer(serializers.Serializer):
    post_id = serializers.UUIDField()  # 投稿UUID
    subject = serializers.CharField(
        max_length=200
    )  # 最大200文字の文字列かどうかを CharField で検証
    body = serializers.CharField()  # 文字列かどうかを CharField で検証
