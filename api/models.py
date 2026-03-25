from django.db import models


class Author(models.Model):
	name = models.CharField(max_length=200)
	bio = models.TextField(blank=True)

	def __str__(self) -> str:
		return self.name


class Book(models.Model):
	title = models.CharField(max_length=255)
	description = models.TextField(blank=True)
	published_date = models.DateField(null=True, blank=True)
	author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
	isbn = models.CharField(max_length=20, blank=True)

	def __str__(self) -> str:
		return self.title
