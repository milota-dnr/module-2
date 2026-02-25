from django import forms
from .models import Movie, Genre

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'type', 'genre', 'year', 'description', 'cover']

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())

class RegistrationForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(min_length=3, widget=forms.PasswordInput())
