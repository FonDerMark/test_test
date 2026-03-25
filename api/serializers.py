from rest_framework import serializers
from .models import Author, Book


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'bio']


class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    author_id = serializers.PrimaryKeyRelatedField(
        source='author', write_only=True, queryset=Author.objects.all()
    )

    class Meta:
        model = Book
        fields = ['id', 'title', 'description', 'published_date', 'isbn', 'author', 'author_id']
