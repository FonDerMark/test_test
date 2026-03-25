import pytest

from api.serializers import AuthorSerializer, BookSerializer
from api.tests.factories import AuthorFactory, BookFactory


@pytest.mark.django_db
def test_author_serializer_serializes_author(author_factory):
    author = author_factory.create()
    ser = AuthorSerializer(author)
    assert ser.data['id'] == author.id
    assert ser.data['name'] == author.name


@pytest.mark.django_db
def test_book_serializer_validates_author_id(author_factory):
    author = author_factory.create()
    data = {
        'title': 'Test Book',
        'description': 'desc',
        'published_date': None,
        'isbn': '12345',
        'author_id': author.id,
    }
    ser = BookSerializer(data=data)
    assert ser.is_valid(), ser.errors
    assert ser.validated_data['author'] == author


@pytest.mark.django_db
def test_book_serializer_outputs_nested_author(book_factory):
    book = book_factory.create()
    ser = BookSerializer(book)
    assert 'author' in ser.data
    assert ser.data['author']['id'] == book.author.id
