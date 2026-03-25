import factory
from factory.django import DjangoModelFactory
from ..models import Author, Book


class AuthorFactory(DjangoModelFactory):
    class Meta:
        model = Author

    name = factory.Faker('name')
    bio = factory.Faker('text')


class BookFactory(DjangoModelFactory):
    class Meta:
        model = Book

    title = factory.Faker('sentence', nb_words=4)
    description = factory.Faker('paragraph')
    published_date = factory.Faker('date')
    author = factory.SubFactory(AuthorFactory)
    isbn = factory.Faker('isbn13')
