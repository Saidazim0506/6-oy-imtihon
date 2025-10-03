from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import Book

# Create your views here.

def index(request):
    books = Book.objects.all()
    return render(request, "app/index.html", context={"books": books})

def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
        return redirect('index')
    return render(request, "app/login.html")

def add_book(request):
    return render(request, "app/add-book.html")

def logout_user(request):
    logout(request)
    return redirect("login_user")