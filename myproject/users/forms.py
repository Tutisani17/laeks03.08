# users/forms.py
from django import forms
from django.core.validators import MinValueValidator, MaxValueValidator, EmailValidator

class RegistrationForm(forms.Form):
    name = forms.CharField(
        label='Имя',
        min_length=2,
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Введите имя'})
    )
    age = forms.IntegerField(
        label='Возраст',
        required=False,
        validators=[MinValueValidator(1), MaxValueValidator(120)],
        widget=forms.NumberInput(attrs={'placeholder': 'Возраст (необязательно)'})
    )
    email = forms.EmailField(
        label='Email',
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'Введите email'})
    )
    password = forms.CharField(
        label='Пароль',
        min_length=8,
        required=True,
        widget=forms.PasswordInput(attrs={'placeholder': 'Пароль'})
    )

class BMIForm(forms.Form):
    weight = forms.FloatField(
        label='Вес (кг)',
        min_value=30,
        max_value=300,
        required=True,
        widget=forms.NumberInput(attrs={'placeholder': 'Вес (от 30 до 300 кг)'})
    )
    height = forms.FloatField(
        label='Рост (см)',
        min_value=100,
        max_value=250,
        required=True,
        widget=forms.NumberInput(attrs={'placeholder': 'Рост (от 100 до 250 см)'})
    )