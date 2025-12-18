from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from datetime import date

from .models import AdminUser, Book, Student


def login_view(request):
    if request.method == "POST":
        uid = request.POST.get('userid')
        pwd = request.POST.get('password')

        if AdminUser.objects.filter(userid=uid, password=pwd).exists():
            request.session['admin'] = uid
            return redirect('dashboard')

        messages.error(request, "Invalid credentials")
        return redirect('login')

    return render(request, 'login.html')


def dashboard(request):
    return render(request, 'dashboard.html')



def add_book(request):
    if request.method == "POST":
        book_id = request.POST.get('book_id')
        title = request.POST.get('title')
        author = request.POST.get('author')
        edition = request.POST.get('edition')
        price = request.POST.get('price')

        if not book_id or not title or not author:
            messages.error(request, "Book ID, Title and Author are required.")
            return redirect('add_book')

        if Book.objects.filter(book_id=book_id).exists():
            messages.error(request, f"Book ID '{book_id}' already exists.")
            return redirect('add_book')

        Book.objects.create(
            book_id=book_id,
            title=title,
            author=author,
            edition=edition or "",
            price=price or 0
        )

        messages.success(request, "Book added successfully.")
        return redirect('show_books')

    return render(request, 'books/add_book.html')

def show_books(request):
    books = Book.objects.all()
    return render(request, 'books/show_books.html', {'books': books})


def edit_book(request, book_id):
    book = get_object_or_404(Book, book_id=book_id)

    if request.method == "POST":
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.edition = request.POST.get('edition')
        book.price = request.POST.get('price') or None
        book.save()

        messages.success(request, "Book updated successfully")
        return redirect('show_books')

    return render(request, 'books/edit_book.html', {'book': book})


def delete_book(request, book_id):
    book = get_object_or_404(Book, book_id=book_id)

    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted successfully")
        return redirect('show_books')

    return render(request, 'books/delete_book.html', {'book': book})


def search_book(request):
    query = request.GET.get('query', '')
    books = Book.objects.filter(
        Q(book_id__icontains=query) |
        Q(title__icontains=query) |
        Q(author__icontains=query)
    ) if query else []

    return render(request, 'books/search_book.html', {
        'books': books,
        'query': query
    })



def issue_book(request):
    if request.method == "POST":
        erp = request.POST.get('erp')
        book_id = request.POST.get('book_id')

        student = get_object_or_404(Student, erp=erp)
        book = get_object_or_404(Book, book_id=book_id)

        if book.issued:
            messages.error(request, "Book already issued")
            return redirect('issue_book')

        if student.no_of_books >= 3:
            messages.error(request, "Student reached issue limit")
            return redirect('issue_book')

        book.issued = True
        book.issued_to = erp
        book.save()

        student.no_of_books += 1
        student.from_date = date.today()
        student.save()

        messages.success(request, "Book issued successfully")
        return redirect('dashboard')

    return render(request, 'circulation/issue_book.html')


def return_book(request):
    if request.method == "POST":
        erp = request.POST.get('erp')
        student = get_object_or_404(Student, erp=erp)

        books = Book.objects.filter(issued_to=erp)
        for book in books:
            book.issued = False
            book.issued_to = None
            book.save()

        student.no_of_books = 0
        student.save()

        messages.success(request, "Books returned successfully")
        return redirect('dashboard')

    return render(request, 'circulation/return_book.html')



def add_student(request):
    if request.method == "POST":
        erp = request.POST.get('erp')
        name = request.POST.get('name')
        course = request.POST.get('course')
        year = request.POST.get('year')
        email = request.POST.get('email')
        contact = request.POST.get('contact')

        if not all([erp, name, course, year, email, contact]):
            messages.error(request, "All fields are required.")
            return redirect('add_student')

        if Student.objects.filter(erp=erp).exists():
            messages.error(request, f"Student ERP '{erp}' already exists.")
            return redirect('add_student')

        Student.objects.create(
            erp=erp,
            name=name,
            course=course,
            year=year,
            email=email,
            contact=contact
        )

        messages.success(request, "Student added successfully.")
        return redirect('show_students')

    return render(request, 'students/add_student.html')


def show_students(request):
    students = Student.objects.all()
    return render(request, 'students/show_students.html', {'students': students})


def student_profile(request, erp):
    student = get_object_or_404(Student, erp=erp)
    books = Book.objects.filter(issued_to=erp)

    return render(request, 'students/student_profile.html', {
        'student': student,
        'books': books
    })



def issue_history(request):
    books = Book.objects.filter(issued=True)
    return render(request, 'reports/issue_history.html', {'books': books})


def overdue_books(request):
    students = Student.objects.filter(no_of_books__gt=0)
    return render(request, 'reports/overdue_books.html', {'students': students})
