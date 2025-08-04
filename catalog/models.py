# catalog/models.py

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import datetime

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название категории")

    def __str__(self):
        return self.name

class Author(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название книги")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, verbose_name="Автор")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, verbose_name="Категория")
    publication_year = models.IntegerField(verbose_name="Год написания")
    description = models.TextField(verbose_name="Описание")
    price_buy = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена покупки")
    price_rent_2w = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Аренда (2 недели)")
    price_rent_1m = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Аренда (1 месяц)")
    price_rent_3m = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Аренда (3 месяца)")
    is_available = models.BooleanField(default=True, verbose_name="Доступна для аренды")

    def __str__(self):
        return self.title

class Rental(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    rental_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата аренды")
    due_date = models.DateTimeField(verbose_name="Срок возврата")

    def is_overdue(self):
        return timezone.now() > self.due_date

    def __str__(self):
        return f'"{self.book.title}" арендована {self.user.username}'
    
class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    purchase_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата покупки")

    def __str__(self):
        return f'"{self.book.title}" куплена {self.user.username}'