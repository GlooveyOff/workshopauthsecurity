# Workshop: аутентификация и авторизация на FastAPI

Учебный проект воркшопа: JWT-аутентификация, роли и разграничение доступа,
асинхронный SQLAlchemy и миграции Alembic.

<img src="https://img.shields.io/badge/Python-16243A?style=flat-square&logo=python&logoColor=FF9F1C" alt="Python" /> <img src="https://img.shields.io/badge/FastAPI-16243A?style=flat-square&logo=fastapi&logoColor=FF9F1C" alt="FastAPI" /> <img src="https://img.shields.io/badge/SQLModel-16243A?style=flat-square&logoColor=FF9F1C" alt="SQLModel" /> <img src="https://img.shields.io/badge/PostgreSQL-16243A?style=flat-square&logo=postgresql&logoColor=FF9F1C" alt="PostgreSQL" /> <img src="https://img.shields.io/badge/Alembic-16243A?style=flat-square&logoColor=FF9F1C" alt="Alembic" />

## Что внутри

- регистрация пользователей и вход по JWT (`/login/access-token`)
- роли `user` и `admin` через связующую таблицу `user_roles`
- проверка токена и прав на каждом защищённом эндпоинте
- CRUD пользователей и «предметов» (`/items`), привязка предметов к пользователю
- пароли — `argon2` / `bcrypt` через `pwdlib`, настройки — `pydantic-settings`
- миграции Alembic: пользователи, роли, предметы, каскады `ON DELETE`

## Запуск

```bash
git clone https://github.com/GlooveyOff/workshopauthsecurity.git
cd workshopauthsecurity

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env          # подставить свой SECRET_KEY
alembic upgrade head
uvicorn app.main:app --reload
```

Документация API — http://127.0.0.1:8000/docs

## Переменные окружения

| Переменная | Назначение |
| :-- | :-- |
| `SECRET_KEY` | ключ подписи JWT |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | время жизни токена, по умолчанию 30 |
| `FIRST_ADMIN_USERNAME` | логин администратора, создаётся при инициализации |
| `FIRST_ADMIN_PASSWORD` | пароль администратора |

Файл `.env` в репозиторий не попадает — используйте `.env.example` как шаблон.

## Эндпоинты

| Метод | Путь | Что делает |
| :-- | :-- | :-- |
| `POST` | `/login/access-token` | выдать JWT по логину и паролю |
| `POST` | `/login/test-token` | проверить токен |
| `GET` `POST` | `/users/` | список и создание пользователей |
| `GET` `PATCH` `DELETE` | `/users/{user_id}` | чтение, изменение, удаление |
| `GET` `POST` | `/users/{user_id}/items` | предметы пользователя |
| `GET` `POST` | `/items/` | список и создание предметов |
| `GET` `PATCH` `DELETE` | `/items/{item_id}` | чтение, изменение, удаление |
| `GET` | `/utils/check-db` | проверка соединения с базой |
