
class Movie:
    def __init__(
        self,
        title,
        year,
        genre,
        director,
        status="planned",
        rating=None,
        note=None,
        id=None
    ):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название фильма не может быть пустым")

        if not isinstance(year, int) or isinstance(year, bool) or year <= 0:
            raise ValueError("Год выпуска должен быть положительным целым числом")

        if not isinstance(genre, str) or not genre.strip():
            raise ValueError("Жанр не может быть пустым")

        if not isinstance(director, str) or not director.strip():
            raise ValueError("Имя режиссёра не может быть пустым")

        if status not in ("watched", "planned"):
            raise ValueError("Статус должен быть watched или planned")

        if rating is not None and (
            not isinstance(rating, int)
            or isinstance(rating, bool)
            or not 1 <= rating <= 10
        ):
            raise ValueError("Оценка должна быть целым числом от 1 до 10")

        if status == "planned" and rating is not None:
            raise ValueError("Запланированный фильм не может иметь оценку")

        if note is not None and not isinstance(note, str):
            raise ValueError("Заметка должна быть строкой")

        if id is not None and (not isinstance(id, int) or isinstance(id, bool) or id <= 0):
            raise ValueError("ID должен быть положительным целым числом")

        self.id = id
        self.title = title
        self.year = year
        self.genre = genre
        self.director = director
        self.status = status
        self.rating = rating
        self.note = note

    def mark_as_watched(self):
        self.status = "watched"

    def set_rating(self, rating):
        if self.status != "watched":
            raise ValueError("Оценивать можно только просмотренные фильмы")

        if (
            not isinstance(rating, int)
            or isinstance(rating, bool)
            or not 1 <= rating <= 10
        ):
            raise ValueError("Оценка должна быть целым числом от 1 до 10")

        self.rating = rating

    def get_info(self):
        return {
            "id": self.id,
            "title": self.title,
            "year": self.year,
            "genre": self.genre,
            "director": self.director,
            "status": self.status,
            "rating": self.rating,
            "note": self.note
        }
