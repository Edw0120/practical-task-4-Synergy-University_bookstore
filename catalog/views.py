from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import SignUpForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
import datetime
from .models import Book, Author, Category, Rental, Purchase
from django.db.models import Q

def book_list(request):
    books = Book.objects.all()
    
    # Получаем параметры фильтрации
    category_id = request.GET.get('category')
    author_id = request.GET.get('author')
    sort_by_year = request.GET.get('sort_by_year')
    
    # ---- НАЧАЛО ЛОГИКИ ПОИСКА ----
    query = request.GET.get('q')
    if query:
        # Ищем совпадения в названии книги ИЛИ в имени/фамилии автора
        books = books.filter(
            Q(title__icontains=query) | 
            Q(author__first_name__icontains=query) |
            Q(author__last_name__icontains=query)
        ).distinct()
    # ---- КОНЕЦ ЛОГИКИ ПОИСКА ----

    # Логика фильтрации и сортировки остается без изменений
    if category_id:
        books = books.filter(category__id=category_id)
    if author_id:
        books = books.filter(author__id=author_id)
    if sort_by_year == 'asc':
        books = books.order_by('publication_year')
    elif sort_by_year == 'desc':
        books = books.order_by('-publication_year')

    categories = Category.objects.all()
    authors = Author.objects.all()

    context = {
        'books': books,
        'categories': categories,
        'authors': authors,
        # 'query': query, # Можно передать обратно в шаблон, если нужно
    }
    return render(request, 'catalog/book_list.html', context)

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Автоматически входим после регистрации
            return redirect('book-list')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'catalog/book_detail.html', {'book': book})

@login_required
def rent_book(request, book_id, duration):
    book = get_object_or_404(Book, pk=book_id)
    if book.is_available:
        due_date = timezone.now()
        if duration == '2w':
            due_date += datetime.timedelta(weeks=2)
        elif duration == '1m':
            due_date += datetime.timedelta(days=30)
        elif duration == '3m':
            due_date += datetime.timedelta(days=90)
        else:
            messages.error(request, 'Неверный срок аренды.')
            return redirect('book-detail', book_id=book.id)

        Rental.objects.create(user=request.user, book=book, due_date=due_date)
        book.is_available = False
        book.save()
        messages.success(request, f'Вы успешно арендовали книгу "{book.title}".')
    else:
        messages.error(request, 'Эта книга уже арендована.')
    
    return redirect('book-detail', book_id=book.id)

@login_required
def buy_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    Purchase.objects.create(user=request.user, book=book)
    messages.success(request, f'Вы успешно купили книгу "{book.title}".')
    return redirect('book-detail', book_id=book.id)

@login_required
def profile(request):
    rentals = Rental.objects.filter(user=request.user).order_by('-due_date')
    purchases = Purchase.objects.filter(user=request.user).order_by('-purchase_date')
    return render(request, 'profile.html', {'rentals': rentals, 'purchases': purchases})