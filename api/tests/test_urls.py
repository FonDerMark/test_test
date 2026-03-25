from django.urls import reverse


def test_router_names_exist():
    # just ensure reversing the named routes does not raise
    reverse('author-list')
    reverse('book-list')
