
def print_header():
    """Выводит заголовок приложения."""
    print("=" * 45)
    print("           MY MOVIE CATALOG")
    print("       Your personal movie collection")
    print("=" * 45)


def print_menu():
    """Выводит главное меню."""
    print("\nГЛАВНОЕ МЕНЮ")
    print("-" * 45)
    print("1. Добавить фильм")
    print("2. Показать все фильмы")
    print("3. Найти фильм")
    print("4. Изменить информацию о фильме")
    print("5. Удалить фильм")
    print("6. Отметить фильм просмотренным")
    print("7. Поставить оценку")
    print("8. Подборки фильмов")
    print("9. Статистика коллекции")
    print("10. Сохранить отчёт")
    print("0. Выход")
    print("-" * 45)


def get_menu_choice():
    """Получает и проверяет выбор пользователя."""
    choice = input("Выберите действие: ").strip()

    if choice not in [str(i) for i in range(11)]:
        print("Ошибка! Выберите пункт от 0 до 10.")
        return None

    return int(choice)
