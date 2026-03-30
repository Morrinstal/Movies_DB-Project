from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Review, Genre
from .forms import MovieForm

def movie_list(request):
    movies = Movie.objects.all().order_by('-release_date') 
    return render(request, 'movies/movie_list.html', {'movies': movies})

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    return render(request, 'movies/movie_detail.html', {'movie': movie})

def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            movie = form.save()
            genres = form.cleaned_data['genres']
            movie.genres.set(genres)
            movie.save()
            return redirect('movie_list') 
        else:
            return render(request, 'movies/add_movie.html', {'form': form})
    
    form = MovieForm()
    genres = Genre.objects.all()
    return render(request, 'movies/add_movie.html', {'form': form, 'genres': genres})


def edit_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    
    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES, instance=movie)
        
        if form.is_valid():
            updated_movie = form.save(commit=False)
            genres = form.cleaned_data['genres']
            updated_movie.genres.set(genres)
            
            if 'poster' in request.FILES:
                updated_movie.poster = request.FILES['poster']
            
            updated_movie.save()
            return redirect('movie_detail', movie_id=movie.id)
            
        else:
            return render(request, 'movies/edit_movie.html', {'form': form, 'movie': movie})

    else:
        form = MovieForm(instance=movie)

    genres = Genre.objects.all()
    return render(request, 'movies/edit_movie.html', {'form': form, 'movie': movie, 'genres': genres})


def delete_movie(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    movie.delete()
    return redirect('movie_list')

def add_review(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        text = request.POST.get('text')
        review = Review(movie=movie, text=text)
        review.save()
        return redirect('movie_detail', movie_id=movie.id)
    return redirect('movie_detail', movie_id=movie.id)

def delete_review(request, review_id):
    review = get_object_or_404(Review, pk=review_id)
    review.delete()
    return redirect('movie_detail', movie_id=review.movie.id)


def movie_list(request):
    sort_by = request.GET.get('sort_by', 'release_date')  

    if sort_by == 'rating':
        movies = Movie.objects.all().order_by('-rating', '-release_date')  
    elif sort_by == 'release_date':
        movies = Movie.objects.all().order_by('-release_date')
    else:
        movies = Movie.objects.all()

    return render(request, 'movies/movie_list.html', {'movies': movies})
