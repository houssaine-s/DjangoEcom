from django import forms # type: ignore
from django.contrib.auth.forms import UserChangeForm  # type: ignore
from .models import User
from .models import User, Admin


class SignUpForm(UserChangeForm):
    firstname = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"placeholder": 'First name', "class":"input-group-lg col-md-12"}))
    lastname = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"placeholder": 'Last name', "class":"input-group-lg col-md-12"}))
    email = forms.EmailField(max_length=150, widget=forms.TextInput(attrs={"placeholder": 'Email address', "class":"input-group-lg col-md-12"}))
    password = forms.CharField(max_length=150, widget=forms.PasswordInput(attrs={"placeholder": 'Password', "class":"input-group-lg col-md-12"}))
    is_livreur = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={"id": "is_livreur"}))
    telephone = forms.CharField(max_length=15, required=False, widget=forms.TextInput(attrs={"placeholder": 'Telephone', "class":"input-group-lg col-md-12"}))
    adresse = forms.CharField(max_length=255, required=False, widget=forms.TextInput(attrs={"placeholder": 'Adresse', "class":"input-group-lg col-md-12"}))

    class Meta:
        model = User
        fields = ['firstname', 'lastname', 'email', 'password', 'is_livreur', 'telephone', 'adresse']


class AdminSignUpForm(UserChangeForm):
    firstname = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"placeholder": 'First name', "class":"input-group-lg col-md-12"}))
    lastname = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"placeholder": 'Last name', "class":"input-group-lg col-md-12"}))
    email = forms.EmailField(max_length=150, widget=forms.TextInput(attrs={"placeholder": 'Email address', "class":"input-group-lg col-md-12"}))
    password = forms.CharField(max_length=150, widget=forms.PasswordInput(attrs={"placeholder": 'Password', "class":"input-group-lg col-md-12"}))
    telephone = forms.CharField(max_length=15, widget=forms.TextInput(attrs={"placeholder": 'Telephone', "class":"input-group-lg col-md-12"}))
    adresse = forms.CharField(max_length=255, widget=forms.TextInput(attrs={"placeholder": 'Adresse', "class":"input-group-lg col-md-12"}))

    class Meta:
        model = Admin
        fields = ['firstname', 'lastname', 'email', 'password', 'telephone', 'adresse']


class LoginForm(forms.Form):
    email = forms.EmailField(max_length=150, label='Email', widget=forms.TextInput(attrs={"placeholder": 'Email address', "class":"input-group-lg col-md-12"}))
    password = forms.CharField(max_length=150, widget=forms.PasswordInput(attrs={"placeholder": 'Password', "class":"input-group-lg col-md-12"}), label='Password')
    is_livreur = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={"id": "is_livreur"}))
