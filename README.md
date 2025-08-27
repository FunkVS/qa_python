# Тестирование класса BooksCollector

## Описание проекта
Проект содержит unit-тесты для приложения `BooksCollector`, которое позволяет установить жанр книг и добавить их в избранное.

## Реализованные тесты

### 1. Тестирование метода add_new_book
- **test_add_new_book_add_two_books** - добавление двух книг в коллекцию
- **test_add_new_book_with_valid_name_length** - добавление книг с корректной длиной названия
- **test_add_new_book_with_too_long_name** - добавление книг со слишком длинным названием

### 2. Тестирование метода set_book_genre
- **test_set_book_genre_with_valid_genre** - установка корректного жанра для книги из списка

### 3. Тестирование метода get_book_genre
- **test_get_book_genre_get_existing_genre** - получение жанра по книге из списка

### 4. Тестирование метода get_books_with_specific_genre
- **test_get_books_with_specific_genre_get_fantasy_genre** - получение книг с определенным жанром (параметризованный)

### 5. Тестирование метода get_books_genre
- **test_get_books_genre_get_two_genres** - получение добавленных книг по жанру

### 6. Тестирование метода get_books_for_children
- **test_get_books_for_children_get_one_valid_book** - получение книги подходящей по жанру для детей

### 7. Тестирование метода add_book_in_favorites
- **test_add_book_in_favorites_add_one_book** - добавляет одну книгу в избранное

### 8. Тестирование метода delete_book_from_favorites
- **test_delete_book_from_favorites_delete_one_book** - удаляет одну книгу из избранного

### 9. Тестирование метода get_list_of_favorites_books
- **test_get_list_of_favorites_books_get_empty_list** - показывает список избранных книг, в который ничего не добавили

## Использованная параметризация
Параметризация для примера применена в 1 тесте:
1. **test_get_books_with_specific_genre_get_fantasy_genre** - получение списка с жанром 'Фантастика'

## Запуск тестов
```bash
pytest -v