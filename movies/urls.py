from django.urls import path
from . import views

# python manage.py loaddata genres.json для наполнения БД жанрами

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('movie/edit/<int:movie_id>/', views.edit_movie, name='edit_movie'),
    path('movie/delete/<int:movie_id>/', views.delete_movie, name='delete_movie'),
    path('add/', views.add_movie, name='add_movie'),
    path('movie/<int:movie_id>/add_review/', views.add_review, name='add_review'),
    path('review/delete/<int:review_id>/', views.delete_review, name='delete_review')
]
