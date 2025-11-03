from rest_framework import serializers


class SendEmailSerializer(serializers.Serializer):
    post_id = serializers.UUIDField()  # 投稿UUID
    subject = serializers.CharField()
    body = serializers.CharField()  

    def validate_subject(self, value: str) -> str:
        # メールヘッダーインジェクション防止のため、CR/LF を禁止
        if "\r" in value or "\n" in value:
            raise serializers.ValidationError("件名に改行は使用できません。")
        return value
