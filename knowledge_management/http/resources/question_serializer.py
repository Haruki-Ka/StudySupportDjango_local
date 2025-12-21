from rest_framework import serializers
from knowledge_management.models import Question


class QuestionCreateSerializer(serializers.Serializer):
    title = serializers.CharField(required=True, allow_blank=True)
    body = serializers.CharField(required=True, allow_blank=True)
    tags = serializers.ListField(child=serializers.IntegerField(), required=False, allow_empty=True)


class QuestionResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ("id", "title", "body", "tags", "author_id", "created_at")
