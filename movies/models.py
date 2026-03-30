from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    release_date = models.DateField()
    country = models.CharField(max_length=100)
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=1
    )
    genres = models.ManyToManyField(Genre, related_name='movies')  

    def __str__(self):
        return self.title
    

class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="reviews") 
    username = models.CharField(max_length=100)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        latest_review = Review.objects.filter(movie=self.movie).order_by('-id').first()
        if latest_review:
            username_suffix = int(latest_review.username.split('testUser')[1]) + 1
        else:
            username_suffix = 0
        self.username = f"testUser{username_suffix}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Review by {self.username} on {self.movie.title}"

