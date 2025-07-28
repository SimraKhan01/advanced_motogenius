from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import UserProfile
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
    print(f"Debug: Name: {user_profile.name}, Vehicles: {user_profile.vehicles}, About: {user_profile.about}")
    return render(request, 'accounts/dashboard.html', {'user_profile': user_profile})

@login_required
def edit_profile(request):
    user_profile = UserProfile.objects.get(user=request.user)
    if request.method == 'POST':
        user_profile.name = request.POST['name']
        user_profile.age = request.POST['age']
        user_profile.vehicles = [request.POST['vehicle1']]  # First vehicle
        if request.POST.get('vehicle2'):  # Optional second vehicle
            user_profile.vehicles.append(request.POST['vehicle2'])
        user_profile.about = request.POST['about']
        user_profile.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('dashboard')
    return render(request, 'accounts/edit_profile.html', {'user_profile': user_profile})