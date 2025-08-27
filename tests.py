import pytest
from main import BooksCollector


class TestBooksCollector:


    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.get_books_genre()) == 2

    def test_add_new_book_with_valid_name_length(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')

        assert 'Дюна' in collector.get_books_genre()

    def test_add_new_book_with_too_long_name(self):
        collector = BooksCollector()
        collector.add_new_book('A' * 41)  # 41 символ

        assert len(collector.get_books_genre()) == 0

    def test_set_book_genre_with_valid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')

        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_get_book_genre_get_existing_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')

        assert collector.get_book_genre('Оно') == 'Ужасы'

    @pytest.mark.parametrize('genre, expected_books', [
        ('Фантастика', ['Дюна', 'Марсианин']),
        ('Ужасы', ['Оно'])
    ])
    def test_get_books_with_specific_genre_get_fantasy_genre(self, genre, expected_books):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Оно')
        collector.add_new_book('Марсианин')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.set_book_genre('Марсианин', 'Фантастика')
        
        result = collector.get_books_with_specific_genre(genre)
        assert result == expected_books

    def test_get_books_genre_get_two_genres(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Оно')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Оно', 'Ужасы')
        genres = collector.get_books_genre()

        assert len(genres) == 2

    def test_get_books_for_children_get_one_valid_book(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_new_book('Дюна')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.set_book_genre('Дюна', 'Фантастика')
        children_books = collector.get_books_for_children()

        assert children_books == ['Дюна']
        assert 'Оно' not in children_books

    def test_add_book_in_favorites_add_one_book(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert 'Дюна' in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites_delete_one_book(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')
        assert 'Дюна' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_get_empty_list(self):
        collector = BooksCollector()
        assert collector.get_list_of_favorites_books() == []
