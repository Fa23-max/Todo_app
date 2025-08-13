from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Task
from django.utils import timezone
from datetime import datetime

# Create your views here.
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def task_create(request):
    if request.method == 'POST':
        title = request.POST['title']
        start_time = request.POST.get('start_time') or None
        end_time = request.POST.get('end_time') or None
        
        # Convert string dates to timezone-aware datetime objects
        if start_time:
            start_time = timezone.make_aware(datetime.strptime(start_time, '%Y-%m-%dT%H:%M'))
        if end_time:
            end_time = timezone.make_aware(datetime.strptime(end_time, '%Y-%m-%dT%H:%M'))
            
        Task.objects.create(title=title, start_time=start_time, end_time=end_time)
        return redirect('task_list')
    return render(request, 'tasks/task_form.html')

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save()
        return redirect('task_list')
    return redirect('task_list')

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return redirect('task_list')
