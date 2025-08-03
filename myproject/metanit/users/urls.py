# users/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.register, name='register'),
    path('bmi/', views.bmi_calculator, name='bmi'),
]