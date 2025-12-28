from django.shortcuts import render, redirect
from .models import Task
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

@login_required
def dashboard(request):
    if request.user.is_superuser:
        tasks = Task.objects.all()
    else:
        tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, 'dashboard.html', {'tasks': tasks})

@login_required
def add_task(request):
    if request.method == 'POST':
        Task.objects.create(
            title=request.POST['title'],
            description=request.POST['description'],
            assigned_to_id=request.POST['assigned_to']
        )
        return redirect('/tasks/dashboard/')
    users = User.objects.all()
    return render(request, 'add_task.html', {'users': users})

@login_required
def update_task(request, id):
    task = Task.objects.get(id=id)
    if request.method == 'POST':
        task.status = request.POST['status']
        task.save()
        return redirect('/tasks/dashboard/')
    return render(request, 'update.html', {'task': task})
