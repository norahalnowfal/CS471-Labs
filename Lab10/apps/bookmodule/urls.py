from django.urls import path
from . import views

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
    path('lab9_part1/listbooks', views.lab10_listbooks, name='books.lab10_listbooks'),
    path('lab9_part1/addbook', views.lab10_addbook, name='books.lab10_addbook'),
    path('lab9_part1/editbook/<int:id>', views.lab10_editbook, name='books.lab10_editbook'),
    path('lab9_part1/deletebook/<int:id>', views.lab10_deletebook, name='books.lab10_deletebook'),
    path('lab9_part2/listbooks', views.lab10_part2_listbooks, name='books.lab10_part2_listbooks'),
    path('lab9_part2/addbook', views.lab10_part2_addbook, name='books.lab10_part2_addbook'),
    path('lab9_part2/editbook/<int:id>', views.lab10_part2_editbook, name='books.lab10_part2_editbook'),
    path('lab9_part2/deletebook/<int:id>', views.lab10_part2_deletebook, name='books.lab10_part2_deletebook'),

]