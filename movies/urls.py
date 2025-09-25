from django.urls import path
from . import views

urlpatterns = [
    path('', views.MovieListView.as_view(), name='movie_list'),
    path('add/', views.MovieCreateView.as_view(), name='movie_add'),
    path('<int:pk>/', views.MovieDetailView.as_view(), name='movie_detail'),
    path('<int:pk>/edit/', views.MovieUpdateView.as_view(), name='movie_update'),
    path('<int:pk>/delete/', views.MovieDeleteView.as_view(), name='movie_delete'),
]
