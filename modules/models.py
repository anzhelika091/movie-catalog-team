class Movie:
    def __init__(self, title, year, genre, director, status, rating, note):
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
        if 1 <= rating <= 10:
            self.rating = rating
        else:
            raise ValueError("Оценка должна быть от 1 до 10")

    def get_info(self):
        return {
            "title": self.title,
            "year": self.year,
            "genre": self.genre,
            "director": self.director,
            "status": self.status,
            "rating": self.rating,
            "note": self.note
        }



