# Marine Life API

海洋生物の種名と個体数を登録し、Simpsonの多様度指数を計算できるAPIです
FastAPIの学習とデータ処理の実装目的で作成しました

## 使用技術

- Python 3.13
- FastAPI
- Uvicorn
- SQLite

## 主な機能

- 海洋生物の種名及び種数登録(POST)
- 海洋生物データの一覧及びSimpsonの多様度指数の取得(GET)

## 多様度指数について

Simpsonの多様度指数を使用しています

計算式：

D = 1 - Σ[k=1,s] (n / N)^2

 s：総種数
 n：各種の個体数  
 N：総個体数  

## APIエンドポイント

### データ登録

POST `/marine_life/`

リクエスト例：

```
{
  "name": "ホンヤドカリ",
  "count": 15
}
```

### データ一覧取得

GET '/marine_life/'

## 起動方法

### 1. 仮想環境の作成

```
python -m venv venv
venv\Scripts\activate
```

### 2.パッケージのインストール

```
pip install -r requirements.txt
```

### 3. サーバー起動

```
uvicorn app.main:app --reload
```

ブラウザで以下にアクセスするとSwagger UIが確認できます

http://127.0.0.1:8000/docs
