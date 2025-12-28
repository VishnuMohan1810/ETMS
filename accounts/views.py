from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Profile

def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = User.objects.create_user(username=username, password=password)
        # Do NOT manually create Profile here
        return redirect("/")
    return render(request, "register.html")

def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            if user.is_superuser:
                login(request, user)
                return redirect('/tasks/dashboard/')

            elif hasattr(user, 'profile') and user.profile.is_approved:
                login(request, user)
                return redirect('/tasks/dashboard/')

    return render(request, 'login.html')

@login_required
def approve_employees(request):
    # show ONLY non-admin, non-approved employees
    users = Profile.objects.filter(
        is_approved=False,
        user__is_superuser=False
    )

    if request.method == 'POST':
        profile_id = request.POST['id']
        Profile.objects.filter(id=profile_id).update(is_approved=True)

    return render(request, 'approve.html', {'users': users})

def logout_view(request):
    logout(request)
    return redirect('/')