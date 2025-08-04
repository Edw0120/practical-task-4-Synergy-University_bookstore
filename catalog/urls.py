from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book-list'),
    path('signup/', views.signup, name='signup'),
    path('profile/', views.profile, name='profile'),
    path('book/<int:book_id>/', views.book_detail, name='book-detail'),
    path('book/<int:book_id>/buy/', views.buy_book, name='buy-book'),
    path('book/<int:book_id>/rent/<str:duration>/', views.rent_book, name='rent-book'),
]