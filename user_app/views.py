from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from .forms import *
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse('Welcome Home user')

def registration_view(request):
    if request.user.is_authenticated:
        return render('home')
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Account created for {user.email} successfully')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return render('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'{user.email} has logged in successfully')
                next_url = request.POST.get('next')or 'home'
                return redirect(next_url)
            else:
                messages.error(request, 'Invalid email address or password')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form':form})