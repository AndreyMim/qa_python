from main import BooksCollector
import pytest



# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:


    @pytest.mark.parametrize('book', ['Гордость и предубеждение и зомби', 'Что делать, если ваш кот хочет вас убить'])
    def test_add_new_book_add_one_books(self, collector, book):

        # добавляем одну книгу
        collector.add_new_book(book)

        # проверяем, что добавилось именно одна
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 1
        assert len(collector.books_genre) == 1


    def test_add_new_book_add_two_books(self, collector):

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.books_genre) == 2


    @pytest.mark.parametrize('name, result',[['', 0], ['A', 1], ['A'*40, 1], ['A'*41, 0]])
    def test_add_new_book_length_40_positive(self, collector, name, result):

        collector.add_new_book(name) 
        # проверяем, что доабавляются кникг с длиной наименования от 1 до 40 символов  
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет ожидаемую длину (result))
        assert len(collector.books_genre) == result


    def test_set_book_genre_positive(self, collector):


        collector.add_new_book('Супербестселлер')        
        collector.set_book_genre('Супербестселлер', 'Детективы') 

        assert collector.get_book_genre('Супербестселлер') == 'Детективы'      


    def test_set_book_genre_negative(self, collector):


        collector.add_new_book('Супербестселлер')        
        collector.set_book_genre('Супербестселлер', 'Бестселлеры') 

        assert collector.get_book_genre('Супербестселлер') == ''      


    def test_get_books_genre_positive(self, collector_3_books):

        assert collector_3_books.get_books_genre() == {'Супербестселлер': 'Комедии', 'Гордость и предубеждение и зомби': 'Ужасы', 'Что делать, если ваш кот хочет вас убить': 'Ужасы'}


    def test_get_books_with_specific_genre_one_book_positive(self, collector_3_books):

         assert collector_3_books.get_books_with_specific_genre('Комедии') == ['Супербестселлер']


    def test_get_books_with_specific_genre_two_book_positive(self, collector_3_books):

        assert collector_3_books.get_books_with_specific_genre('Ужасы') == ['Гордость и предубеждение и зомби', 'Что делать, если ваш кот хочет вас убить']


    def test_get_books_for_children_positive(self, collector_3_books):

        assert collector_3_books.get_books_for_children() == ['Супербестселлер']


    def test_get_books_for_children_negative(self, collector_3_books):

        collector_3_books.set_book_genre('Супербестселлер', 'Ужасы')
        assert collector_3_books.get_books_for_children() == []

    @pytest.mark.parametrize('name, result', [['Супербестселлер', ['Супербестселлер']], ['Ужасселлер', []]])
    def test_add_book_to_favorites_positive(self, collector_3_books, name, result):

        collector_3_books.add_book_in_favorites(name)
        assert collector_3_books.get_list_of_favorites_books() == result


    def test_delete_book_from_favorites_positive(self, collector_3_books):

        collector_3_books.add_book_in_favorites('Супербестселлер')
        collector_3_books.delete_book_from_favorites('Супербестселлер')
        assert collector_3_books.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books(self, collector_3_books):
            collector_3_books.add_book_in_favorites('Супербестселлер')
            collector_3_books.add_book_in_favorites('Гордость и предубеждение и зомби')  
            assert collector_3_books.get_list_of_favorites_books() == ['Супербестселлер', 'Гордость и предубеждение и зомби']
