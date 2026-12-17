from main import BooksCollector
import pytest

@pytest.fixture
def collector():
    return BooksCollector()

@pytest.fixture
def collector_3_books():
    collector = BooksCollector()
    
    collector.add_new_book('Супербестселлер')        
    collector.set_book_genre('Супербестселлер', 'Комедии') 

    collector.add_new_book('Гордость и предубеждение и зомби')
    collector.set_book_genre('Гордость и предубеждение и зомби', 'Ужасы')

    collector.add_new_book('Что делать, если ваш кот хочет вас убить')
    collector.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Ужасы')

    return collector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

  
    # # пример теста:
    # # обязательно указывать префикс test_
    # # дальше идет название метода, который тестируем add_new_book_
    # # затем, что тестируем add_two_books - добавление двух книг
    # def test_add_new_book_add_two_books(self):
    #     # создаем экземпляр (объект) класса BooksCollector
    #     collector = BooksCollector()

    #     # добавляем две книги
    #     collector.add_new_book('Гордость и предубеждение и зомби')
    #     collector.add_new_book('Что делать, если ваш кот хочет вас убить')

    #     # проверяем, что добавилось именно две
    #     # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
    #     assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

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


    def test_add_new_book_zero_length_negative(self, collector):
        collector.add_new_book('')
        # проверяем, что ничего не добавилось 
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 0
        assert len(collector.books_genre) == 0


    def test_add_new_book_length_40_positive(self, collector):
        collector.add_new_book('A'*40)
        # проверяем, что ничего не добавилось 
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 0
        assert len(collector.books_genre) == 1


    def test_add_new_book_toolong_length_negative(self, collector):
        collector.add_new_book('A'*41)
        # проверяем, что ничего не добавилось 
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 0
        assert len(collector.books_genre) == 0


    def test_set_book_genre_positive(self, collector):
        # collector = BooksCollector()

        collector.add_new_book('Супербестселлер')        
        collector.set_book_genre('Супербестселлер', 'Детективы') 

        assert collector.get_book_genre('Супербестселлер') == 'Детективы'      


    def test_set_book_genre_negative(self, collector):
        # collector = BooksCollector()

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


    def test_add_and_delete_book_from_favorites_positive(self, collector_3_books):

        collector_3_books.add_book_in_favorites('Супербестселлер')
        assert collector_3_books.get_list_of_favorites_books() == ['Супербестселлер']

        collector_3_books.delete_book_from_favorites('Супербестселлер')
        assert collector_3_books.get_list_of_favorites_books() == []
