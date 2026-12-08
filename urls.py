from django.urls import path
from kitob import views

app_name = 'books'

urlpatterns = [
    path('', views.home_view, name='home'),

    path('<int:pk>/', views.detail_view, name='detail'),
    path('book/create/', views.book_create_view, name='book-create'),
    path('book/update/<int:pk>/', views.book_update_view, name='book-update'),
    path('book/delete/<int:pk>/', views.book_delete_view, name='book-delete'),

    path('author/create/', views.author_create_view, name='author-create'),
    path('author/delete/<int:pk>/', views.author_delete_view, name='author-delete'),
    path('author/update/<int:pk>/', views.author_update_view, name='author-update'),

    path('category/update/<int:pk>/', views.category_update_view, name='category-update'),
    path('category/delete/<int:pk>/', views.category_delete_view, name='category-delete'),
    path('category/create/', views.category_create_view, name='category-create')
]
