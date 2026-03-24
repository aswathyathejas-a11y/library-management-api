from django.urls import path
from .views import AuthorListCreateView, BookListCreateView, BorrowerListCreateView

urlpatterns = [
    path('authors/', AuthorListCreateView.as_view()),
    path('books/', BookListCreateView.as_view()),
    path('borrowers/', BorrowerListCreateView.as_view()),
]