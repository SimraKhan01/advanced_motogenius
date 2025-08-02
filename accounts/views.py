from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import UserProfile, Feedback
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    user_profile = UserProfile.objects.get(user=request.user)
    return render(request, 'accounts/dashboard.html', {'user_profile': user_profile})

@login_required
def edit_profile(request):
    user_profile = UserProfile.objects.get(user=request.user)
    if request.method == 'POST':
        user_profile.name = request.POST['name']
        user_profile.age = request.POST['age']
        vehicles = [request.POST['vehicle1']]
        if request.POST.get('vehicle2'):
            vehicles.append(request.POST['vehicle2'])
        user_profile.vehicles = vehicles
        user_profile.about = request.POST['about']
        user_profile.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('dashboard')
    return render(request, 'accounts/edit_profile.html', {'user_profile': user_profile})

def submit_feedback(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        message = request.POST.get('message')
        if email and message:
            Feedback.objects.create(email=email, message=message)
            messages.success(request, 'Feedback submitted successfully.')
        else:
            messages.error(request, 'Both fields are required.')
    return redirect('dashboard')