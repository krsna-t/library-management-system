from django.db import models
class AdminUser(models.Model):
    userid = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)
    def __str__(self):
        return self.userid

class Book(models.Model):
    book_id = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    edition = models.CharField(max_length=50)
    price = models.IntegerField()
    issued = models.BooleanField(default=False)
    issued_to = models.CharField(max_length=20, blank=True, null=True)
    def __str__(self):
        return f"{self.title} ({self.book_id})"

class Student(models.Model):
    erp = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    course = models.CharField(max_length=100)
    year = models.CharField(max_length=10)
    email = models.EmailField()
    contact = models.CharField(max_length=15)
    no_of_books = models.IntegerField(default=0)
    from_date = models.DateField(null=True, blank=True)
    to_date = models.DateField(null=True, blank=True)
    def __str__(self):
        return f"{self.name} ({self.erp})"
# Create your models here.
