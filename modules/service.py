
class MovieService:
    """Класс для работы с коллекцией фильмов."""

    def search_movies(self, movies, query):
        """Поиск фильмов по названию, жанру или году."""
        query = str(query).lower().strip()

        results = []

        for movie in movies:
            if (
                query in movie.title.lower()
                or query in movie.genre.lower()
                or query == str(movie.year)
            ):
                results.append(movie)

        return results

    def filter_by_genre(self, movies, genre):
        """Фильтрация фильмов по жанру."""
        return [
            movie for movie in movies
            if movie.genre.lower() == genre.lower()
        ]

    def filter_by_status(self, movies, status):
        """Фильтрация по статусу просмотра."""
        return [
            movie for movie in movies
            if movie.status == status
        ]

    def filter_by_rating(self, movies, min_rating):
        """Поиск фильмов с оценкой не ниже заданной."""
        return [
            movie for movie in movies
            if movie.rating is not None
            and movie.rating >= min_rating
        ]

    def calculate_statistics(self, movies):
        """Подсчёт статистики коллекции."""

        total = len(movies)

        watched = sum(
            1 for movie in movies
            if movie.status == "watched"
        )

        planned = sum(
            1 for movie in movies
            if movie.status == "planned"
        )

        rated_movies = [
            movie for movie in movies
            if movie.rating is not None
        ]

        if rated_movies:
            average_rating = sum(
                movie.rating for movie in rated_movies
            ) / len(rated_movies)
        else:
            average_rating = 0

        genres = {}

        for movie in movies:
            genres[movie.genre] = genres.get(movie.genre, 0) + 1

        return {
            "total": total,
            "watched": watched,
            "planned": planned,
            "average_rating": round(average_rating, 2),
            "genres": genres
        }
