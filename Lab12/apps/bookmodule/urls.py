from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index, name='books.index'),
    path('list_books/', views.list_books, name='books.list_books'),
    path('<int:bookId>/', views.viewbook, name='books.view_one_book'),
    path('aboutus/', views.aboutus, name='books.aboutus'),
    path('html5/links', views.links, name='books.links'),
    path('html5/text/formatting', views.formatting, name='books.formatting'),
    path('html5/listing', views.listing, name='books.listing'),
    path('html5/tables', views.tables, name='books.tables'),
    path('search', views.search, name='books.search'),
    path('simple/query', views.simple_query, name='books.simple_query'),
    path('complex/query', views.complex_query, name='books.complex_query'),
    path('lab8/task1', views.lab8_task1, name='books.lab8_task1'),
    path('lab8/task2', views.lab8_task2, name='books.lab8_task2'),
    path('lab8/task3', views.lab8_task3, name='books.lab8_task3'),
    path('lab8/task4', views.lab8_task4, name='books.lab8_task4'),
    path('lab8/task5', views.lab8_task5, name='books.lab8_task5'),
    path('lab8/task7', views.lab8_task7, name='books.lab8_task7'),
    path('lab11/liststudents', views.lab11_liststudents, name='books.lab11_liststudents'),
    path('lab11/addstudent', views.lab11_addstudent, name='books.lab11_addstudent'),
    path('lab11/editstudent/<int:id>', views.lab11_editstudent, name='books.lab11_editstudent'),
    path('lab11/deletestudent/<int:id>', views.lab11_deletestudent, name='books.lab11_deletestudent'),
    path('lab11/liststudents2', views.lab11_liststudents2, name='books.lab11_liststudents2'),
    path('lab11/addstudent2', views.lab11_addstudent2, name='books.lab11_addstudent2'),
    path('lab11/editstudent2/<int:id>', views.lab11_editstudent2, name='books.lab11_editstudent2'),
    path('lab11/deletestudent2/<int:id>', views.lab11_deletestudent2, name='books.lab11_deletestudent2'),
    path('lab11/uploadimage', views.lab11_uploadimage, name='books.lab11_uploadimage'),
    path('lab11/listimages', views.lab11_listimages, name='books.lab11_listimages'),





]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
