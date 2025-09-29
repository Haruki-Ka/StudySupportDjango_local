# app_name/serializers.py

from rest_framework import serializers
from django.contrib.auth import get_user_model

# 現在のプロジェクトで使われているユーザーモデルを取得
User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    # パスワードは読み取り専用ではなく、入力時のみ必要であることを示す
    password = serializers.CharField(write_only=True)

    class Meta:
        # 対象とするモデルとフィールドを指定
        model = User
        fields = ('username', 'email', 'password', 'id')
        # idは読み取り専用にして、クライアントからの入力を拒否
        read_only_fields = ('id',)

    # ユーザーモデルのsave()をオーバーライドして、パスワードをハッシュ化して保存する
    def create(self, validated_data):
        # validated_dataからパスワードを取り出す
        password = validated_data.pop('password')

        # Userオブジェクトを作成
        user = User.objects.create(**validated_data)

        # パスワードをハッシュ化してセット
        user.set_password(password)
        user.save()

        return user