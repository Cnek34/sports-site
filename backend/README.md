# Backend — Sports Site API

Для запуска нужен **Python 3.12**. База SQLite хранится в файле `backend/sports_site.db`.

## Windows (PowerShell)

Из корня проекта:

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

## macOS / Linux

Из корня проекта:

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m alembic upgrade head
python -m uvicorn app.main:app --reload
```

Окружение, зависимости и `.env` создаются при первом запуске. Если `.env` уже есть,
не перезаписывайте его. Для следующих запусков достаточно применить новые миграции
и запустить Uvicorn из папки `backend`.

## JWT_SECRET_KEY

Перед первым запуском сервера сгенерируйте секрет для подписи JWT-токенов:

Windows (из папки `backend`):

```powershell
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(32))"
```

macOS / Linux (с активированным окружением):

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

В `backend/.env` раскомментируйте `JWT_SECRET_KEY` и вставьте полученное значение
после `=`. Ключ должен содержать не менее 32 символов. Храните его в секрете,
не добавляйте `.env` в Git. После изменения ключа перезапустите сервер;
ранее выданные токены перестанут работать.

- Swagger: http://localhost:8000/docs
- Проверка сервера и БД: http://localhost:8000/api/health

Остановка сервера — `Ctrl+C`.
