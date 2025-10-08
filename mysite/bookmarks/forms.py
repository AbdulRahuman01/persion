from django import forms
from .models import Bookmark
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class BookmarkForm(forms.ModelForm):
    class Meta:
        model = Bookmark
        fields = ['title', 'url']

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "email")
