すぐ消すmdファイル一時用



ユーザー登録
curl -X POST http://localhost:8000/api/auth/register/ -H "Content-Type: application/json" -d '{"username": "tesuse13222", "email": "test@example.com", "password": "mypassword123"}'

検証用  
失敗するパターン(認証情報なし)
curl -X GET http://localhost:8000/api/profile/

成功するパターン(認証情報あり)
curl -X POST \
  http://localhost:8000/api/auth/login/ \
  -H 'Content-Type: application/json' \
  -d '{
    "username": "tesuse1322",
    "password": "mypassword123"
}'

tokenが返ってくる
{"token":"e8e70f0639dddcd377e25e5cb74c9f25941abd3a"}

tokenを使って認証情報ありのリクエストを送る
curl -X GET \
  http://localhost:8000/api/profile/ \
  -H 'Authorization: Token e8e70f0639dddcd377e25e5cb74c9f25941abd3a'


curl -X POST http://localhost:8000/api/auth/logout/ \
  -H "Authorization: Token e324eb5ce3cff07f0e6bbeec0c23ae87cd998ad7"
curl -X POST http://localhost:8000/api/auth/logout/ \
  -H "Authorization: Token bfc995700ed9a5b0a04ec17232e8a57ef79864e9"

IDEのdjangoエラーが出る場合、djangoのpycharm->setting->project interpreterで新しく作成する。
作成したら新しく作成したinterpreterを選択して、右の+ボタンで追加。
python3 -m venv venv 
追加後 
source venv/bin/activate で有効化
pip install djangoをする