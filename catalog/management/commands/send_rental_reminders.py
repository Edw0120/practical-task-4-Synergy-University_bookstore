from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.utils import timezone
from catalog.models import Rental
import datetime

class Command(BaseCommand):
    help = 'Отправляет напоминания пользователям об окончании срока аренды'

    def handle(self, *args, **options):
        # Ищем аренды, которые истекают через 3 дня
        three_days_from_now = timezone.now() + datetime.timedelta(days=3)
        
        # Ищем аренды, которые уже просрочены, но напоминание не отправлялось
        overdue_rentals = Rental.objects.filter(due_date__lte=three_days_from_now, due_date__gte=timezone.now())

        self.stdout.write(f'Найдено {overdue_rentals.count()} аренд для напоминания.')

        for rental in overdue_rentals:
            subject = f'Напоминание об аренде книги "{rental.book.title}"'
            message = (
                f'Здравствуйте, {rental.user.username}!\n\n'
                f'Напоминаем, что срок аренды книги "{rental.book.title}" '
                f'истекает {rental.due_date.strftime("%d.%m.%Y")}.\n\n'
                'Пожалуйста, не забудьте ее вернуть или продлить аренду.'
            )
            
            # Для отправки почты нужно настроить email-бэкенд в settings.py
            # send_mail(subject, message, 'no-reply@bookstore.com', [rental.user.email])

            # В консоль для демонстрации
            self.stdout.write(f'Отправлено напоминание для {rental.user.username} по книге "{rental.book.title}"')
        
        self.stdout.write(self.style.SUCCESS('Задача по отправке напоминаний завершена.'))