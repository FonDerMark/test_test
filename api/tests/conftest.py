import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(db):
    User = get_user_model()
    return User.objects.create_user(username='testuser', password='password')


@pytest.fixture
def auth_api_client(api_client, user):
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def author_factory(db):
    from api.tests.factories import AuthorFactory
    return AuthorFactory


@pytest.fixture
def book_factory(db):
    from api.tests.factories import BookFactory
    return BookFactory
