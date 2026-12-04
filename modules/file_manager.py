
import json
from pathlib import Path

from modules.models import Movie


def save_movies(movies, file_path="data/movies.json"):
    path = Path(file_path)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        movies_data = [movie.get_info() for movie in movies]

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                movies_data,
                file,
                ensure_ascii=False,
                indent=4
            )

    except OSError as error:
        raise OSError(f"Не удалось сохранить фильмы: {error}") from error


def load_movies(file_path="data/movies.json"):
    path = Path(file_path)

    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            movies_data = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError("Файл содержит некорректный JSON") from error

    if not isinstance(movies_data, list):
        raise ValueError("В JSON-файле должен находиться список фильмов")

    movies = [Movie(**movie_data) for movie_data in movies_data]

    return movies
