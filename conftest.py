import pytest
from main import BooksCollector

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
