from django.forms import ModelForm
from .models import Book,Student,Student2,Product

class BookForm(ModelForm):

    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'price',
            'edition'
        ]

class StudentForm(ModelForm):

    class Meta:
        model = Student
        fields = [
            'name',
            'age',
            'address'
        ]

class Student2Form(ModelForm):

    class Meta:
        model = Student2

        fields = [
            'name',
            'age',
            'addresses'
        ]

class ProductForm(ModelForm):

    class Meta:
        model = Product

        fields = [
            'name',
            'image'
        ]