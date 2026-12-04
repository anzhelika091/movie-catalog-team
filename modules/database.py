
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

from .models import Movie


# Загрузка настроек из .env в корневой папке проекта
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)


class DatabaseManager:
    def __init__(self):
        self.connection = None

    def connect(self):
        """Подключается к базе данных PostgreSQL."""

        required_vars = [
            "DB_HOST",
            "DB_NAME",
            "DB_USER",
            "DB_PASSWORD"
        ]

        missing_vars = [
            var for var in required_vars
            if not os.getenv(var) or not os.getenv(var).strip()
        ]

        if missing_vars:
            raise ValueError(
                "Ошибка конфигурации: отсутствуют обязательные "
                f"переменные окружения: {', '.join(missing_vars)}. "
                "Проверьте файл .env."
            )

        if self.connection is None or self.connection.closed:
            self.connection = psycopg.connect(
                host=os.getenv("DB_HOST"),
                port=int(os.getenv("DB_PORT", "5432")),
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD")
            )

        return self.connection

    def close(self):
        """Закрывает соединение с базой данных."""
        if self.connection is not None:
            if not self.connection.closed:
                self.connection.close()
            self.connection = None

    def add_movie(self, movie):
        """Добавляет фильм в базу данных."""
        connection = self.connect()

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO films
                    (title, year, genre, director, status, rating, note)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    RETURNING id
                    """,
                    (
                        movie.title,
                        movie.year,
                        movie.genre,
                        movie.director,
                        movie.status,
                        movie.rating,
                        movie.note
                    )
                )

                movie_id = cursor.fetchone()[0]

            connection.commit()
            movie.id = movie_id

            return movie_id

        except Exception:
            connection.rollback()
            raise

    def get_movies(self):
        """Возвращает список всех фильмов в виде объектов Movie."""
        connection = self.connect()

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, title, year, genre, director,
                           status, rating, note
                    FROM films
                    ORDER BY id
                    """
                )

                rows = cursor.fetchall()

            connection.commit()

            movies = []

            for row in rows:
                movie = Movie(
                    id=row[0],
                    title=row[1],
                    year=row[2],
                    genre=row[3],
                    director=row[4],
                    status=row[5],
                    rating=row[6],
                    note=row[7]
                )
                movies.append(movie)

            return movies

        except Exception:
            connection.rollback()
            raise

    def update_movie(self, movie_id, **fields):
        """Изменяет указанные поля фильма."""
        allowed_fields = {
            "title",
            "year",
            "genre",
            "director",
            "status",
            "rating",
            "note"
        }

        if not fields:
            raise ValueError("Не указаны поля для изменения")

        if not set(fields).issubset(allowed_fields):
            raise ValueError("Передано неизвестное поле")

        connection = self.connect()

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, title, year, genre, director,
                           status, rating, note
                    FROM films
                    WHERE id = %s
                    """,
                    (movie_id,)
                )

                row = cursor.fetchone()

                if row is None:
                    connection.commit()
                    return False

                movie_data = {
                    "id": row[0],
                    "title": row[1],
                    "year": row[2],
                    "genre": row[3],
                    "director": row[4],
                    "status": row[5],
                    "rating": row[6],
                    "note": row[7]
                }

                movie_data.update(fields)

                updated_movie = Movie(**movie_data)

                cursor.execute(
                    """
                    UPDATE films
                    SET title = %s,
                        year = %s,
                        genre = %s,
                        director = %s,
                        status = %s,
                        rating = %s,
                        note = %s
                    WHERE id = %s
                    """,
                    (
                        updated_movie.title,
                        updated_movie.year,
                        updated_movie.genre,
                        updated_movie.director,
                        updated_movie.status,
                        updated_movie.rating,
                        updated_movie.note,
                        movie_id
                    )
                )

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

    def delete_movie(self, movie_id):
        """Удаляет фильм по его ID."""
        connection = self.connect()

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM films WHERE id = %s",
                    (movie_id,)
                )

                deleted = cursor.rowcount > 0

            connection.commit()
            return deleted

        except Exception:
            connection.rollback()
            raise
