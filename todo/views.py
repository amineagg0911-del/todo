from django.shortcuts import get_object_or_404, redirect, render
from .models import Task
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. You can now log in.")
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})

@login_required(login_url='login')
def tasks_list(request):
    tasks = Task.objects.all()
    search_query = request.GET.get('search')
    if search_query:
        tasks = tasks.filter(title__icontains=search_query)
    context = {
        'tasks': tasks
    }
    return render(request, 'todo/index.html', context)

@login_required(login_url='login')
def create_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
        return redirect('tasks-list')
    return redirect('tasks-list')

@login_required(login_url='login')
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('tasks-list')

@login_required(login_url='login')
def update_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        new_title = request.POST.get('title')
        complete = request.POST.get('complete') == 'on'
        task.title = new_title
        task.complete = complete
        task.save()
        return redirect('tasks-list')
    context = {
        'task': task
    }
    return render(request, 'todo/update_task.html', context)