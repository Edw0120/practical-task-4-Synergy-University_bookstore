# catalog/admin.py

from django.contrib import admin
from django.utils import timezone # Импортируем timezone
from .models import Category, Author, Book, Rental, Purchase # Добавляем Purchase

# Класс RentalAdmin и регистрация простых моделей остаются как есть

class BookAdmin(admin.ModelAdmin):
    # Добавляем наш новый метод 'rental_status' в список отображаемых полей
    list_display = ('title', 'author', 'is_available', 'rental_status', 'price_buy')
    list_filter = ('is_available', 'category', 'author')
    search_fields = ('title', 'author__last_name')
    
    # Этот метод будет вычислять значение для колонки rental_status
    def rental_status(self, obj):
        if obj.is_available:
            return "Доступна"
        try:
            # Ищем активную аренду для этой книги
            rental = Rental.objects.get(book=obj, due_date__gte=timezone.now())
            return f'Арендована {rental.user.username} до {rental.due_date.strftime("%d.%m.%Y")}'
        except Rental.DoesNotExist:
            return "Недоступна (ошибка статуса)"
    
    rental_status.short_description = 'Статус аренды' # Название колонки в админке

class RentalAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'rental_date', 'due_date', 'is_overdue')
    list_filter = ('user', 'due_date')
    
# Регистрируем все модели
admin.site.register(Category)
admin.site.register(Author)
admin.site.register(Book, BookAdmin) # Используем наш кастомный класс
admin.site.register(Rental, RentalAdmin)
admin.site.register(Purchase) # Не забываем зарегистрировать покупки