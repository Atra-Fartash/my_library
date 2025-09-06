from django.urls import path
from books.views import books_list, books_list_json

urlpatterns = [
    path('list/', books_list),
    path('json/', books_list_json)
]