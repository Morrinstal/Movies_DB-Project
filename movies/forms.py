from django import forms
from .models import Movie, Genre

class MovieForm(forms.ModelForm):
    genres = forms.ModelMultipleChoiceField(
        queryset=Genre.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True,
        label="Выберите жанры"
    )

    class Meta:
        model = Movie
        fields = ['title', 'description', 'release_date', 'country', 'rating', 'genres', 'poster']
        widgets = {
            'rating': forms.NumberInput(attrs={
                'min': 1,
                'max': 5,
                'step': 1,
                'required': True
            })
        }
