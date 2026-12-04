import pytest
from types import SimpleNamespace
from unittest.mock import MagicMock

from modules.database import DatabaseManager


@pytest.fixture
def db():
    return DatabaseManager()


@pytest.fixture
def mock_connection(db, monkeypatch):
    connection = MagicMock()
    connection.closed = False

    cursor = MagicMock()
    cursor.__enter__.return_value = cursor
    cursor.__exit__.return_value = False

    connection.cursor.return_value = cursor
    monkeypatch.setattr(db, "connect", lambda: connection)

    return connection, cursor


def test_connect_checks_required_environment_variables(db, monkeypatch):
    for variable in ("DB_HOST", "DB_NAME", "DB_USER", "DB_PASSWORD"):
        monkeypatch.delenv(variable, raising=False)

    with pytest.raises(ValueError, match="отсутствуют обязательные"):
        db.connect()


def test_add_movie(db, mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (10,)

    movie = SimpleNamespace(
        title="Inception",
        year=2010,
        genre="Sci-Fi",
        director="Christopher Nolan",
        status="watched",
        rating=9,
        note="Great film",
        id=None
    )

    movie_id = db.add_movie(movie)

    assert movie_id == 10
    assert movie.id == 10
    connection.commit.assert_called_once()


def test_get_movies(db, mock_connection, monkeypatch):
    connection, cursor = mock_connection
    cursor.fetchall.return_value = [
        (1, "Inception", 2010, "Sci-Fi", "Christopher Nolan",
         "watched", 9, "Great film")
    ]

    monkeypatch.setattr(
        "modules.database.Movie",
        lambda **data: SimpleNamespace(**data)
    )

    movies = db.get_movies()

    assert len(movies) == 1
    assert movies[0].title == "Inception"
    assert movies[0].rating == 9
    connection.commit.assert_called_once()


def test_update_movie(db, mock_connection, monkeypatch):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = (
        1, "Inception", 2010, "Sci-Fi", "Christopher Nolan",
        "watched", 9, "Great film"
    )

    monkeypatch.setattr(
        "modules.database.Movie",
        lambda **data: SimpleNamespace(**data)
    )

    result = db.update_movie(1, rating=10)

    assert result is True
    connection.commit.assert_called_once()


def test_update_movie_returns_false_when_not_found(db, mock_connection):
    connection, cursor = mock_connection
    cursor.fetchone.return_value = None

    result = db.update_movie(999, rating=8)

    assert result is False


def test_update_movie_rejects_unknown_field(db):
    with pytest.raises(ValueError, match="неизвестное поле"):
        db.update_movie(1, unknown="value")


def test_update_movie_rejects_empty_fields(db):
    with pytest.raises(ValueError, match="Не указаны поля"):
        db.update_movie(1)


def test_delete_movie(db, mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 1

    result = db.delete_movie(1)

    assert result is True
    connection.commit.assert_called_once()


def test_delete_movie_returns_false_when_not_found(db, mock_connection):
    connection, cursor = mock_connection
    cursor.rowcount = 0

    result = db.delete_movie(999)

    assert result is False
    connection.commit.assert_called_once()