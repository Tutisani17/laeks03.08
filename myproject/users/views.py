# users/views.py
from django.shortcuts import render
from .forms import RegistrationForm, BMIForm

def register(request):
    message = ''
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            message = 'Данные приняты'
            form = RegistrationForm()  # очистить форму после успешной отправки
        else:
            message = ''
    else:
        form = RegistrationForm()
    return render(request, 'users/register.html', {'form': form, 'message': message})

def bmi_calculator(request):
    result = None
    if request.method == 'POST':
        form = BMIForm(request.POST)
        if form.is_valid():
            weight = form.cleaned_data['weight']
            height_cm = form.cleaned_data['height']
            height_m = height_cm / 100
            bmi = weight / (height_m ** 2)
            result = round(bmi, 2)
            form = BMIForm()  # очистить форму после расчёта
    else:
        form = BMIForm()
    return render(request, 'users/bmi.html', {'form': form, 'result': result})