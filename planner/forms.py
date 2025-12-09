from django import forms
from .models import Project, Task

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description']  # Only these fields exist in Project

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'project']  # Only these fields exist in Task
