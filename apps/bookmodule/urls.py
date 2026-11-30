from django.urls import path
from . import views

urlpatterns = [

    # -------------------------
    # Lab3 (saved for future use)
    # -------------------------

    # path('', views.index),
    # path('index2/<int:val1>/', views.index2),
    # path('<int:bookId>', views.viewbook),

    # -------------------------
    # Lab4 (active code)
    # -------------------------

    path('', views.index, name="books.index"),
    path('list_books/', views.list_books, name="books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path('html5/links/', views.html_links, name='books.html_links'),
    path('html5/text/formatting/', views.text_formatting, name='books.text_formatting'),
    path('html5/lists/', views.lists, name='books.lists'),
    path('html5/tables/', views.tables, name='books.tables'),path('search/', views.search, name='books.search'),
    path('simple/query/', views.simple_query, name='books.simple.query'),
    path('complex/query/', views.complex_query, name='books.complex.query'),
    path('add_books/', views.add_books, name='add_books'),
    path('lab8/task1/', views.lab8_task1, name='books.lab8.task1'),
    path('lab8/task2/', views.lab8_task2, name='books.lab8.task2'),
    path('lab8/task3/', views.lab8_task3, name='books.lab8.task3'),
    path('lab8/task4/', views.lab8_task4, name='books.lab8.task4'),
    path('lab8/task5/', views.lab8_task5, name='books.lab8.task5'),
    path('lab8/add_students/', views.add_students, name='books.add_students'),
    path('lab8/task7/', views.lab8_task7, name='books.lab8.task7'),
    path('lab9/add_data/',views.add_lab9_data,name='books.lab9.add_data'),
    path('lab9/task1/', views.lab9_task1, name='books.lab9.task1'),
    path('lab9/task2/', views.lab9_task2, name='books.lab9.task2'),
    path('lab9/task3/', views.lab9_task3, name='books.lab9.task3'),
    path('lab9/task4/', views.lab9_task4, name='books.lab9.task4'),
    path('lab9/task5/', views.lab9_task5, name='books.lab9.task5'),
    path('lab9/task6/', views.lab9_task6, name='books.lab9.task6'),
    path('lab10/listbooks/', views.list_books_lab10, name='books.lab10.list'),
    path('lab10/addbook/', views.add_book_lab10, name='books.lab10.add'),
    path('lab10/editbook/<int:id>/', views.edit_book_lab10, name='books.lab10.edit'),
    path('lab10/deletebook/<int:id>/', views.delete_book_lab10, name='books.lab10.delete'),
    path('lab10/forms/addbook/', views.add_book_form, name='books.lab10.form.add'),
    path('lab10/forms/editbook/<int:id>/', views.edit_book_form, name='books.lab10.form.edit'),
    path('lab10/forms/deletebook/<int:id>/', views.delete_book_form, name='books.lab10.form.delete'),
    path('lab11/students/',views.students_list,name='students.list'),
    path('lab11/students/add/',views.add_student,name='students.add'),
    path('lab11/students/edit/<int:id>/',views.edit_student,name='students.edit'),
    path('lab11/students/delete/<int:id>/',views.delete_student,name='students.delete'),
    path('lab11/task2/students/',views.student2_list,name='student2.list'),
    path('lab11/task2/add/',views.add_student2,name='student2.add'),
    path('lab11/task2/add_addresses/',views.add_addresses2,name='addresses2.add'),
    path('lab11/task3/addproduct/',views.add_product,name='product.add'),




]
