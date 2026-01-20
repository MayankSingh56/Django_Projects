from django.shortcuts import render
from todo.models import Task

def home(request):
    task = Task.objects.filter(completed_at=False)
    context = {
        "tasks": task
    }
    return render(request, 'home.html' , context)
