import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_create_author_then_book(api_client):
    author_data = {'name': 'Int Author', 'bio': 'Integration bio'}
    a_resp = api_client.post(reverse('author-list'), author_data, format='json')
    assert a_resp.status_code == 201
    author_id = a_resp.data['id']

    book_data = {'title': 'Integration Book', 'description': '', 'published_date': None, 'isbn': '1111', 'author_id': author_id}
    b_resp = api_client.post(reverse('book-list'), book_data, format='json')
    assert b_resp.status_code == 201

    # retrieve book and check nested author
    detail = api_client.get(reverse('book-detail', args=[b_resp.data['id']])).data
    assert detail['author']['id'] == author_id
