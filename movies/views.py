from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Movie

# List all movies
class MovieListView(ListView):
    model = Movie
    template_name = 'movies/movie_list.html'

# Show details of a movie
class MovieDetailView(DetailView):
    model = Movie
    template_name = 'movies/movie_detail.html'

# Add new movie
class MovieCreateView(CreateView):
    model = Movie
    template_name = 'movies/movie_form.html'
    fields = ['name', 'director', 'rating']
    success_url = reverse_lazy('movie_list')

# Edit existing movie
class MovieUpdateView(UpdateView):
    model = Movie
    template_name = 'movies/movie_form.html'
    fields = ['name', 'director', 'rating']
    success_url = reverse_lazy('movie_list')

# Delete a movie
class MovieDeleteView(DeleteView):
    model = Movie
    template_name = 'movies/movie_confirm_delete.html'
    success_url = reverse_lazy('movie_list')
