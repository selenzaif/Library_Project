from django.urls import path
from . import views
from .views import BookListView


urlpatterns = [
    path('', views.index, name='index'),
    path('books/', BookListView.as_view(), name='books'),  
    path('book/<int:pk>', views.BookDetailView.as_view(), name='book-detail'),
]
urlpatterns += [
    path('mybooks/', views.LoanedBooksByUserListView.as_view(), name='my-borrowed'),
    path('borrowed/', views.LoanedBooksByAllListView.as_view(), name='all-borrowed'),

]