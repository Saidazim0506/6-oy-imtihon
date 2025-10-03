from django.urls import path
from .views import index, login_user, add_book, logout_user

urlpatterns = [
    path('', index, name="index"),
    path('login/', login_user, name="login_user"),
    path('addbook/', add_book, name="add_book"),
    path('logout/', logout_user, name="logout_user"),
]