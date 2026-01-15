from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            password=password
        )
        login(request, user)
        return redirect('home')

    return render(request, 'accounts/signup.html')


from django.contrib.auth import authenticate

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'accounts/login.html')

from django.contrib.auth import logout

def user_logout(request):
    logout(request)
    return redirect('home')

