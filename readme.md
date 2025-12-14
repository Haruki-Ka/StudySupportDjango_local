# 起動方法

## docker起動 (環境汚したく人向け)

### イメージのビルド
```bash
docker-compose build
```

### コンテナの起動
```bash
docker-compose up
```

### DBのマイグレート
新規にDB作成した場合、若しくはDBに変更があった場合
```bash
docker-compose exec web python manage.py migrate
```

### テストデータのimport /cd test
```bash
docker-compose exec web python manage.py loaddata users.json posts.json likes.json
```

### 起動確認
http://localhost:8000  
にアクセス

## pythonインタープリターインストールした向け初期設定(docker使わない場合)

### venvの設定
```bash
python3 -m venv venv
```

### 仮想環境を有効化
```bash
source venv/bin/activate
```

### パッケージのインストール
```bash
pip install -r requirements.txt
```

### サーバー起動
```bash
python manage.py runserver
```

### 起動確認
http://localhost:8000  
にアクセス