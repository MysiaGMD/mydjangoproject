from django.urls import path
from .views import book_list, book_detail, search_books
from . import views


urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('search/', views.search_books, name='search'),
    path('feedback/', views.feedback, name='feedback'),
    path('accounts/', include('accounts.urls')),    
]
