from django.shortcuts import render, redirect
from todo.models import Task

def home(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'tasks': tasks})