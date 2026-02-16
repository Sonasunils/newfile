from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student, Profile
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['course','age','address']
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['photo','bio']
