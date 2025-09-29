すぐ消すmdファイル一時用



ユーザー登録
curl -X POST http://localhost:8000/register/ -H "Content-Type: application/json" -d '{"username": "testuser", "email": "test@example.com", "password": "mypassword123"}'

検証用  
失敗するパターン(認証情報なし)
curl -X GET http://localhost:8000/api/profile/

成功するパターン(認証情報あり)
curl -X POST \
  http://localhost:8000/api/token-auth/ \
  -H 'Content-Type: application/json' \
  -d '{
    "username": "testuser",
    "password": "pass7777"
}'

tokenが返ってくる
{"token":"e8e70f0639dddcd377e25e5cb74c9f25941abd3a"}

tokenを使って認証情報ありのリクエストを送る
curl -X GET \
  http://localhost:8000/api/profile/ \
  -H 'Authorization: Token e8e70f0639dddcd377e25e5cb74c9f25941abd3a'


IDEのdjangoエラーが出る場合、djangoのpycharm->setting->project interpreterで新しく作成する。
作成したら新しく作成したinterpreterを選択して、右の+ボタンで追加。
python3 -m venv venv 
追加後 
source venv/bin/activate で有効化
pip install djangoをする