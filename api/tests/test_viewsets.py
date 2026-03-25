import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_author_create_and_list(api_client):
    data = {'name': 'New Author', 'bio': 'Bio'}
    resp = api_client.post(reverse('author-list'), data, format='json')
    assert resp.status_code == 201
    list_resp = api_client.get(reverse('author-list'))
    assert list_resp.status_code == 200


@pytest.mark.django_db
def test_create_book_with_author(api_client, author_factory):
    author = author_factory.create()
    data = {'title': 'B', 'description': '', 'published_date': None, 'isbn': 'isbn', 'author_id': author.id}
    resp = api_client.post(reverse('book-list'), data, format='json')
    assert resp.status_code == 201
    # check nested author in returned payload
    assert resp.data['author']['id'] == author.id
