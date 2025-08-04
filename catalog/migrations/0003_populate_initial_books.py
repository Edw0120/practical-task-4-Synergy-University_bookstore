# catalog/migrations/0004_populate_initial_books.py (или ваш номер)

from django.db import migrations

# Список данных для наших книг
CATEGORIES_DATA = ["Фантастика", "Фэнтези", "Классика", "Современная проза", "Детектив"]

AUTHORS_DATA = [
    {"first_name": "Аркадий", "last_name": "Стругацкий"},
    {"first_name": "Дж. Р. Р.", "last_name": "Толкин"},
    {"first_name": "Виктор", "last_name": "Пелевин"},
    {"first_name": "Джордж", "last_name": "Оруэлл"},
    {"first_name": "Джоан", "last_name": "Роулинг"},
    {"first_name": "Федор", "last_name": "Достоевский"},
]

BOOKS_DATA = [
    {
        "title": "Пикник на обочине", "author_last_name": "Стругацкий", "category_name": "Фантастика",
        "publication_year": 1972, "price_buy": 550, "price_rent_2w": 120, "price_rent_1m": 180, "price_rent_3m": 300,
        "description": "Классика советской фантастики о таинственной Зоне, оставленной пришельцами."
    },
    {
        "title": "Властелин колец: Братство Кольца", "author_last_name": "Толкин", "category_name": "Фэнтези",
        "publication_year": 1954, "price_buy": 900, "price_rent_2w": 200, "price_rent_1m": 300, "price_rent_3m": 500,
        "description": "Начало великой эпопеи о походе хоббита Фродо с целью уничтожения Кольца Всевластия."
    },
    {
        "title": "Generation «П»", "author_last_name": "Пелевин", "category_name": "Современная проза",
        "publication_year": 1999, "price_buy": 700, "price_rent_2w": 150, "price_rent_1m": 220, "price_rent_3m": 400,
        "description": "Культовый роман о поколении, которое взрослело в 90-е, и о рекламе как новой религии."
    },
    {
        "title": "1984", "author_last_name": "Оруэлл", "category_name": "Классика",
        "publication_year": 1949, "price_buy": 450, "price_rent_2w": 100, "price_rent_1m": 150, "price_rent_3m": 250,
        "description": "Знаменитая антиутопия о тоталитарном государстве и Большом Брате."
    },
    {
        "title": "Гарри Поттер и философский камень", "author_last_name": "Роулинг", "category_name": "Фэнтези",
        "publication_year": 1997, "price_buy": 850, "price_rent_2w": 180, "price_rent_1m": 270, "price_rent_3m": 480,
        "description": "История о мальчике, который выжил и отправился в школу чародейства и волшебства Хогвартс."
    },
    {
        "title": "Преступление и наказание", "author_last_name": "Достоевский", "category_name": "Классика",
        "publication_year": 1866, "price_buy": 400, "price_rent_2w": 80, "price_rent_1m": 120, "price_rent_3m": 200,
        "description": "Философский роман о студенте Романе Раскольникове, терзаемом моральными дилеммами."
    }
]


def populate_data(apps, schema_editor):
    # Получаем модели, чтобы работать с ними в миграции
    # (напрямую импортировать модели в миграциях - плохая практика)
    Category = apps.get_model('catalog', 'Category')
    Author = apps.get_model('catalog', 'Author')
    Book = apps.get_model('catalog', 'Book')

    # Создаем категории
    categories_map = {}
    for cat_name in CATEGORIES_DATA:
        category, _ = Category.objects.get_or_create(name=cat_name)
        categories_map[cat_name] = category

    # Создаем авторов
    authors_map = {}
    for author_data in AUTHORS_DATA:
        author, _ = Author.objects.get_or_create(**author_data)
        authors_map[author_data['last_name']] = author

    # Создаем книги
    for book_data in BOOKS_DATA:
        author = authors_map[book_data.pop('author_last_name')]
        category = categories_map[book_data.pop('category_name')]
        Book.objects.create(author=author, category=category, **book_data)


def reverse_populate_data(apps, schema_editor):
    # Эта функция будет выполняться при откате миграции для очистки данных
    Category = apps.get_model('catalog', 'Category')
    Author = apps.get_model('catalog', 'Author')
    Book = apps.get_model('catalog', 'Book')
    
    # Удаляем только те объекты, которые мы точно создали
    book_titles = [b['title'] for b in BOOKS_DATA]
    author_last_names = [a['last_name'] for a in AUTHORS_DATA]
    
    Book.objects.filter(title__in=book_titles).delete()
    Author.objects.filter(last_name__in=author_last_names).delete()
    Category.objects.filter(name__in=CATEGORIES_DATA).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0002_purchase'),  # Замените на имя вашей последней миграции
    ]

    operations = [
        migrations.RunPython(populate_data, reverse_code=reverse_populate_data),
    ]