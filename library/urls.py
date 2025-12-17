from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('books/', views.show_books, name='show_books'),
    path('books/add/', views.add_book, name='add_book'),
    path('books/edit/<str:book_id>/', views.edit_book, name='edit_book'),
    path('books/delete/<str:book_id>/', views.delete_book, name='delete_book'),
    path('books/search/', views.search_book, name='search_book'),

    path('issue/', views.issue_book, name='issue_book'),
    path('return/', views.return_book, name='return_book'),

    path('students/', views.show_students, name='show_students'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/<str:erp>/', views.student_profile, name='student_profile'),

    path('reports/issues/', views.issue_history, name='issue_history'),
    path('reports/overdue/', views.overdue_books, name='overdue_books'),
]
