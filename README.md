# AI Knowledge Hub

Markdown の技術メモや議事録を管理し、生成 AI による自動要約・タグ抽出・RAG（引用元つき検索・SSE ストリーミング回答）を実現することを目指す、FastAPI ベースのバックエンドアプリケーションです。

## 技術スタック

- **Language**: Python 3.12
- **Framework**: FastAPI / Pydantic v2 / Uvicorn
- **Database**: PostgreSQL（`pgvector`） / SQLAlchemy 2.0（非同期・`asyncpg`） / Alembic
- **Tooling**: uv / Ruff / Pyright / pytest（`pytest-asyncio` / `httpx2`）
- **Planned**: JWT 認証 / LLM API（Structured Outputs・Embedding・SSE）

## 現在の実装状況

- [x] 開発・品質チェック基盤（`uv` / `ruff` / `pyright` / `pytest`）
- [x] ドキュメント管理 REST API（インメモリ CRUD・タグ検索・ページネーション・Pydantic バリデーション）
- [x] 自動テスト（`pytest` + `TestClient`）
- [x] レイヤード設計への分割・DI（`Protocol` + `Depends`）・例外ハンドリング分離
- [x] PostgreSQL + SQLAlchemy 2.0 + Alembic による永続化・実 DB 非同期テスト
- [ ] JWT 認証・認可・設定管理・構造化ログ
- [ ] 生成 AI 連携（自動要約・タグ抽出・`pgvector` RAG・SSE ストリーミング）

## セットアップ・起動

```bash
# 依存関係をインストール
uv sync

# 環境変数ファイルを作成（必要に応じて値を編集）
cp .env.example .env

# PostgreSQL コンテナを起動
docker compose up -d

# DB マイグレーションを適用
uv run alembic upgrade head

# 開発サーバーを起動（Swagger UI: http://127.0.0.1:8000/docs）
uv run uvicorn practice.main:app --reload
```

## テスト・静的解析

DB 結合テストを含むため、事前に `docker compose up -d` で PostgreSQL を起動してから実行します（テスト内の変更は SAVEPOINT ロールバックで自動破棄されます）。

```bash
uv run pytest -v
uv run ruff check .
uv run pyright
```
