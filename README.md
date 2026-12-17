# qa_python

#h1 Спринт 4. Финальное задание 

Созданы фикстуры:  

1. collector - пустая коллекция BooksCollector()  
2. collector_3_books - коллекция из трех книг  

Тесты:
 1. test_add_new_book_add_two_books - добавление двух книг в коллецию
 2. test_add_new_book_zero_length_negative - попытка добавить книгу с пустым наименованием
 3. test_add_new_book_length_40_positive - добавление книги с наименованием предельной длины (40 символов)
 4. test_add_new_book_toolong_length_negative - попытка добавить книгу с наименованием превышающим предельную длину (> 40 символов)
 5. test_set_book_genre_positive - установление разрешенного жанра книги
 6. test_set_book_genre_inegative - попытка установление разрешенного жанра книги
 7. test_get_books_genre_positive - получение полного списка книг
 8. test_get_books_with_specific_genre_one_book_positive  - получение списка из одной книги по жанру
 9. test_get_books_with_specific_genre_two_book_positive  - получение списка из двух книг по жанру
10. test_get_books_for_children_positive - получение списка книги для детей при их наличии
11. test_get_books_for_children_negative - получение списка книги для детей при их отсутствии
12. test_add_and_delete_book_from_favorites_positive - добавление книги в список фаворитов и удаление из списка