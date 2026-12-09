
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'You have successfully registered!')
            return redirect('/users/login')
        else:
            messages.error(request, 'Registration failed. Please check your information.')
    else:
        form = UserCreationForm()

    return render(request, 'usermodule/register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            auth_login(request, form.get_user())
            messages.success(request, 'Login successful!')
            return redirect('/books/')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()

    return render(request, 'usermodule/login.html', {'form': form})


@login_required
def logout_user(request):
    if request.method == 'POST':
        auth_logout(request)
        messages.success(request, 'You have successfully logged out!')
        return redirect('/users/login')

    return redirect('/books/')
