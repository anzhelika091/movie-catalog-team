
from modules.database import DatabaseManager
from modules.file_manager import save_movies
from modules.menu_ui import print_header, print_menu, get_menu_choice
from modules.models import Movie
from modules.service import MovieService


def read_text(prompt):
    """Получает непустой текст."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Поле не может быть пустым.")


def read_int(prompt, minimum=None, maximum=None):
    """Получает целое число с проверкой."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Введите целое число.")
            continue

        if minimum is not None and value < minimum:
            print(f"Число должно быть не меньше {minimum}.")
            continue

        if maximum is not None and value > maximum:
            print(f"Число должно быть не больше {maximum}.")
            continue

        return value


def print_movies(movies):
    """Выводит список фильмов."""
    if not movies:
        print("\nФильмы не найдены.")
        return

    for movie in movies:
        status = "Просмотрен" if movie.status == "watched" else "В планах"
        rating = movie.rating if movie.rating is not None else "Нет"
        note = movie.note if movie.note else "Нет"

        print("\n" + "-" * 45)
        print(f"ID: {movie.id}")
        print(f"Название: {movie.title}")
        print(f"Год: {movie.year}")
        print(f"Жанр: {movie.genre}")
        print(f"Режиссёр: {movie.director}")
        print(f"Статус: {status}")
        print(f"Оценка: {rating}")
        print(f"Заметка: {note}")

    print("-" * 45)


def add_movie(database):
    """Добавляет новый фильм."""
    print("\nДОБАВЛЕНИЕ ФИЛЬМА")

    title = read_text("Название: ")
    year = read_int("Год выпуска: ", minimum=1)
    genre = read_text("Жанр: ")
    director = read_text("Режиссёр: ")
    note = input("Заметка (необязательно): ").strip() or None

    movie = Movie(
        title=title,
        year=year,
        genre=genre,
        director=director,
        note=note
    )

    movie_id = database.add_movie(movie)
    print(f"\nФильм успешно добавлен! ID: {movie_id}")


def show_all_movies(database):
    """Показывает все фильмы."""
    movies = database.get_movies()
    print_movies(movies)


def search_movie(database, service):
    """Ищет фильмы по названию, жанру или году."""
    query = read_text("Введите название, жанр или год: ")
    movies = database.get_movies()

    results = service.search_movies(movies, query)
    print_movies(results)


def edit_movie(database):
    """Изменяет информацию о фильме."""
    movie_id = read_int("Введите ID фильма: ", minimum=1)
    movies = database.get_movies()

    movie = next(
        (item for item in movies if item.id == movie_id),
        None
    )

    if movie is None:
        print("Фильм с таким ID не найден.")
        return

    print("\nОставьте поле пустым, чтобы не менять значение.")
    changes = {}

    title = input(f"Название [{movie.title}]: ").strip()
    year = input(f"Год [{movie.year}]: ").strip()
    genre = input(f"Жанр [{movie.genre}]: ").strip()
    director = input(f"Режиссёр [{movie.director}]: ").strip()

    if title:
        changes["title"] = title

    if year:
        try:
            new_year = int(year)
            if new_year <= 0:
                raise ValueError
            changes["year"] = new_year
        except ValueError:
            print("Год должен быть положительным целым числом.")
            return

    if genre:
        changes["genre"] = genre

    if director:
        changes["director"] = director

    if not changes:
        print("Изменения не внесены.")
        return

    database.update_movie(movie_id, **changes)
    print("Информация о фильме обновлена!")


def delete_movie(database):
    """Удаляет фильм."""
    movie_id = read_int("Введите ID фильма: ", minimum=1)

    movies = database.get_movies()
    movie = next(
        (item for item in movies if item.id == movie_id),
        None
    )

    if movie is None:
        print("Фильм с таким ID не найден.")
        return

    print(f"Вы собираетесь удалить: {movie.title}")
    confirmation = input("Подтвердить удаление? (да/нет): ").strip().lower()

    if confirmation in ("да", "д", "yes", "y"):
        if database.delete_movie(movie_id):
            print("Фильм удалён.")
        else:
            print("Не удалось удалить фильм.")
    else:
        print("Удаление отменено.")


def mark_as_watched(database):
    """Отмечает фильм как просмотренный."""
    movie_id = read_int("Введите ID фильма: ", minimum=1)
    movies = database.get_movies()

    movie = next(
        (item for item in movies if item.id == movie_id),
        None
    )

    if movie is None:
        print("Фильм с таким ID не найден.")
        return

    if movie.status == "watched":
        print("Этот фильм уже отмечен как просмотренный.")
        return

    database.update_movie(movie_id, status="watched")
    print("Фильм отмечен как просмотренный!")


def rate_movie(database):
    """Ставит оценку фильму."""
    movie_id = read_int("Введите ID фильма: ", minimum=1)
    movies = database.get_movies()

    movie = next(
        (item for item in movies if item.id == movie_id),
        None
    )

    if movie is None:
        print("Фильм с таким ID не найден.")
        return

    rating = read_int("Оценка от 1 до 10: ", minimum=1, maximum=10)

    movie.set_rating(rating)
    database.update_movie(movie_id, rating=rating)

    print("Оценка сохранена!")


def movie_collections(database, service):
    """Формирует подборки фильмов."""
    print("\nПОДБОРКИ ФИЛЬМОВ")
    print("1. По жанру")
    print("2. По минимальной оценке")
    print("3. По статусу")
    print("0. Назад")

    choice = input("Выберите вариант: ").strip()
    movies = database.get_movies()

    if choice == "1":
        genre = read_text("Введите жанр: ")
        results = service.filter_by_genre(movies, genre)

    elif choice == "2":
        rating = read_int("Минимальная оценка: ", 1, 10)
        results = service.filter_by_rating(movies, rating)

    elif choice == "3":
        print("1. Просмотренные")
        print("2. Запланированные")
        status_choice = input("Выберите статус: ").strip()

        if status_choice == "1":
            status = "watched"
        elif status_choice == "2":
            status = "planned"
        else:
            print("Неверный выбор.")
            return

        results = service.filter_by_status(movies, status)

    elif choice == "0":
        return

    else:
        print("Неверный выбор.")
        return

    print_movies(results)


def show_statistics(database, service):
    """Выводит статистику коллекции."""
    movies = database.get_movies()
    stats = service.calculate_statistics(movies)

    print("\nСТАТИСТИКА КОЛЛЕКЦИИ")
    print("-" * 35)
    print(f"Всего фильмов: {stats['total']}")
    print(f"Просмотрено: {stats['watched']}")
    print(f"Запланировано: {stats['planned']}")
    print(f"Средняя оценка: {stats['average_rating']}")

    print("\nРаспределение по жанрам:")

    if stats["genres"]:
        for genre, count in stats["genres"].items():
            print(f"{genre}: {count}")
    else:
        print("Коллекция пока пуста.")


def save_report(database):
    """Сохраняет коллекцию в JSON-файл."""
    movies = database.get_movies()
    save_movies(movies)

    print("Отчёт сохранён в data/movies.json")


def main():
    database = DatabaseManager()
    service = MovieService()

    try:
        database.connect()
    except Exception as error:
        print("\nНе удалось подключиться к PostgreSQL.")
        print(f"Причина: {error}")
        print("Проверьте файл .env и настройки базы данных.")
        return

    print("\nПодключение к PostgreSQL выполнено успешно!")

    try:
        while True:
            print_header()
            print_menu()

            choice = get_menu_choice()

            if choice is None:
                continue

            if choice == 0:
                print("До свидания!")
                break

            try:
                if choice == 1:
                    add_movie(database)

                elif choice == 2:
                    show_all_movies(database)

                elif choice == 3:
                    search_movie(database, service)

                elif choice == 4:
                    edit_movie(database)

                elif choice == 5:
                    delete_movie(database)

                elif choice == 6:
                    mark_as_watched(database)

                elif choice == 7:
                    rate_movie(database)

                elif choice == 8:
                    movie_collections(database, service)

                elif choice == 9:
                    show_statistics(database, service)

                elif choice == 10:
                    save_report(database)

            except Exception as error:
                print(f"\nОшибка при выполнении операции: {error}")

            input("\nНажмите Enter, чтобы продолжить...")

    finally:
        database.close()


if __name__ == "__main__":
    main()
