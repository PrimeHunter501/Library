from django.shortcuts import render, get_object_or_404
from .models import Book

def home(request):
    return render(request, "books/home.html")

def books_list(request):
    libros = Book.objects.all()

    return render(
        request,
        "books/book_list.html",
        {"libros": libros}
    )

def book_detail(request, libro_id):
    libro = get_object_or_404(Book, id=libro_id)

    return render(
        request,
        "books/book_detail.html",
        {"libro": libro}
    )
