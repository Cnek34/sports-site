"""Общие параметры подключений приложения, миграций и тестов."""

from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine


def configure_engine(engine: AsyncEngine) -> AsyncEngine:
    if engine.dialect.name == "sqlite":

        @event.listens_for(engine.sync_engine, "connect")
        def sqlite_connect(connection, _):
            # SQLAlchemy использует lower() для ILIKE; стандартный SQLite не понижает кириллицу.
            connection.create_function("lower", 1, lambda value: value.lower() if value is not None else None)
            cursor = connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.execute("PRAGMA busy_timeout=5000")
            cursor.close()

    return engine


def make_engine(url: str, **kwargs) -> AsyncEngine:
    return configure_engine(create_async_engine(url, **kwargs))
