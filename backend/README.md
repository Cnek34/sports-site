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

## Первый пользователь

После применения миграций создайте администратора из папки `backend`.
Если сервер уже запущен, откройте второй терминал.

Windows:

```powershell
.\.venv\Scripts\python.exe -m app.cli create-user --email admin@example.com --full-name "Администратор" --role admin
```

macOS / Linux (с активированным окружением):

```bash
python -m app.cli create-user --email admin@example.com --full-name "Администратор" --role admin
```

Замените email и имя своими. Команда запросит пароль (минимум 8 символов);
при вводе символы не отображаются.

Для входа откройте Swagger, выполните `POST /api/auth/login` со своим email
и паролем. Скопируйте `access_token`, нажмите **Authorize** и вставьте токен.
Текущего пользователя можно проверить через `GET /api/auth/me`.

Обычных пользователей можно регистрировать через `POST /api/auth/register` —
они получают роль `team_rep`. Администратор назначает остальные роли через
`PATCH /api/users/{id}/role`.

- Swagger: http://localhost:8000/docs
- Проверка сервера и БД: http://localhost:8000/api/health

Остановка сервера — `Ctrl+C`.
