import tempfile
import unittest
from pathlib import Path

from modules.models import Movie
from modules.file_manager import save_movies, load_movies


class TestFileManager(unittest.TestCase):

    def test_save_and_load_movies(self):
        movies = [
            Movie(
                "Interstellar",
                2014,
                "Sci-Fi",
                "Christopher Nolan",
                status="watched",
                rating=10,
                note="Amazing movie",
                id=101
            ),
            Movie(
                "Inception",
                2010,
                "Sci-Fi",
                "Christopher Nolan",
                status="planned",
                rating=None,
                note=None,
                id=102
            )
        ]

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "movies.json"

            save_movies(movies, file_path)
            loaded_movies = load_movies(file_path)

            self.assertEqual(len(loaded_movies), 2)

            for original, loaded in zip(movies, loaded_movies):
                self.assertIsInstance(loaded, Movie)
                self.assertEqual(loaded.id, original.id)
                self.assertEqual(loaded.title, original.title)
                self.assertEqual(loaded.year, original.year)
                self.assertEqual(loaded.genre, original.genre)
                self.assertEqual(loaded.director, original.director)
                self.assertEqual(loaded.status, original.status)
                self.assertEqual(loaded.rating, original.rating)
                self.assertEqual(loaded.note, original.note)

    def test_load_missing_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "missing.json"

            loaded_movies = load_movies(file_path)

            self.assertEqual(loaded_movies, [])

    def test_load_invalid_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "broken.json"
            file_path.write_text("{invalid json", encoding="utf-8")

            with self.assertRaises(ValueError):
                load_movies(file_path)

    def test_load_invalid_structure(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "wrong.json"
            file_path.write_text(
                '{"title": "Interstellar"}',
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                load_movies(file_path)

    def test_save_to_directory_raises_error(self):
        movie = Movie(
            "Interstellar",
            2014,
            "Sci-Fi",
            "Christopher Nolan"
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            directory_path = Path(temp_dir)

            with self.assertRaises(OSError):
                save_movies([movie], directory_path)


if __name__ == "__main__":
    unittest.main()