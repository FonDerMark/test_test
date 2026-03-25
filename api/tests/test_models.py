import pytest

from api.models import Author, Book


@pytest.mark.django_db
def test_author_str(author_factory):
    author = author_factory.create()
    assert str(author) == author.name


@pytest.mark.django_db
def test_book_str(book_factory):
    book = book_factory.create()
    assert str(book) == book.title


@pytest.mark.django_db
def test_cascade_delete(author_factory, book_factory):
    author = author_factory.create()
    book_factory.create(author=author)
    assert Book.objects.filter(author_id=author.id).exists()
    author.delete()
    assert not Book.objects.filter(author_id=author.id).exists()
