from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from app.core.config import BACKEND_DIR, Settings
from app.models import Match, Tournament
from app.models.enums import UserRole
from tests.conftest import TestSession, test_engine
from tests.test_tournaments import create_teams, create_tournament, generate


def test_sqlite_relative_path_does_not_depend_on_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    settings = Settings(_env_file=None, database_url="sqlite+aiosqlite:///./sports_site.db")
    assert settings.database_url.endswith((BACKEND_DIR / "sports_site.db").as_posix())


async def test_sqlite_foreign_keys_are_enabled():
    if test_engine.dialect.name != "sqlite":
        pytest.skip("Проверка режима SQLite")
    async with TestSession() as session:
        assert await session.scalar(text("PRAGMA foreign_keys")) == 1
        assert await session.scalar(text("SELECT lower('УРФУ')")) == "урфу"
        session.add(
            Tournament(
                organizer_id=999999,
                name="Invalid FK",
                format="round_robin",
                start_date=datetime(2026, 12, 1).date(),
                end_date=datetime(2026, 12, 31).date(),
            )
        )
        with pytest.raises(IntegrityError):
            await session.commit()
        await session.rollback()


async def test_persisted_datetime_remains_aware(client, make_user, make_team):
    _, owner = await make_user(UserRole.organizer)
    tournament = await create_tournament(client, owner)
    teams = await create_teams(client, make_user, make_team, 2)
    await client.post(f"/api/tournaments/{tournament['id']}/teams", json={"team_ids": teams}, headers=owner)
    [match] = (await generate(client, owner, tournament["id"])).json()
    expected = datetime(2026, 12, 5, 10, tzinfo=UTC) + timedelta(hours=-5)
    async with TestSession() as session:
        stored = await session.get(Match, match["id"])
        assert stored.scheduled_at == expected
        assert stored.scheduled_at.utcoffset() == timedelta(0)
