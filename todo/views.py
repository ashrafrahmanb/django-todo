from django.shortcuts import render, redirect, get_object_or_404
from django.core.exceptions import ValidationError
from django.contrib import messages
from .models import Task

# Create your views here.
def add_task(request):
    if request.method == 'POST':
        try:
            task = request.POST['task']
            if not task.strip():
                raise ValidationError('Task cannot be empty')
                
            task_id = request.POST.get('task_id')
            if task_id:
                task_obj = get_object_or_404(Task, id=task_id)
                task_obj.task = task
                task_obj.full_clean()
                task_obj.save()
            else:
                new_task = Task(task=task)
                new_task.full_clean()
                new_task.save()
            messages.success(request, f'Task {task} added successfully!')
            return redirect('home')
        except (KeyError, ValidationError) as e:
            messages.error(request, str(e))
            tasks = Task.objects.all().order_by('-created_at')
            return render(request, 'home.html', {'tasks': tasks})
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'tasks': tasks})
    
def mark_as_done(request, id):
    try:
        task = get_object_or_404(Task, id=id)
        task.completed = True
        task.save()
        messages.info(request, f'Task {task.task} marked as done!')
    except Exception as e:
        messages.error(request, str(e))
    return redirect('home')

def delete_task(request, id):
    try:
        task = get_object_or_404(Task, id=id)
        task_name = task.task
        task.delete()
        messages.warning(request, f'Task {task_name} deleted successfully!')
    except Exception as e:
        messages.error(request, str(e))
    return redirect('home')

def edit_task(request, id):
    try:
        tasks = Task.objects.all().order_by('-created_at')
        task = get_object_or_404(Task, id=id)
        return render(request, 'home.html', {'task_obj': task, 'tasks': tasks})
    except Exception as e:
        messages.error(request, str(e))
        tasks = Task.objects.all().order_by('-created_at')
        return render(request, 'home.html', {'tasks': tasks})

def mark_as_undone(request, id):
    try:
        task = get_object_or_404(Task, id=id)
        task.completed = False
        task.save()
        messages.info(request, f'Task {task.task} marked as undone!')
    except Exception as e:
        messages.error(request, str(e))
    return redirect('home')