from django.shortcuts import render, redirect
from .models import Project, Task
from .forms import ProjectForm, TaskForm

def dashboard(request):
    projects = Project.objects.filter(created_by=request.user)
    tasks = Task.objects.filter(created_by=request.user)
    return render(request, 'planner/dashboard.html', {'projects': projects, 'tasks': tasks})

def project_add(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.created_by = request.user
            project.save()
            return redirect('dashboard')
    else:
        form = ProjectForm()
    return render(request, 'planner/project_form.html', {'form': form})

def task_add(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            return redirect('dashboard')
    else:
        form = TaskForm()
    return render(request, 'planner/task_form.html', {'form': form})
