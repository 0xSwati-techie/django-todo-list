from django.shortcuts import render, redirect,get_object_or_404
from .models import Task
from django.utils import timezone


def home(request):

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        Task.objects.create(
            title=title,
            description=description
        )

        return redirect("home")

    tasks = Task.objects.all()

    return render(request, "tasks/home.html", {"tasks": tasks})

def edit_task(request, pk):

    task = get_object_or_404(Task, id=pk)

    if request.method == "POST":

        task.title = request.POST.get("title")
        task.description = request.POST.get("description")

        task.save()

        return redirect("home")

    return render(request, "tasks/edit.html", {"task": task})

def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk)

    if request.method == "POST":
        task.delete()
        return redirect("home")

    return render(request, "tasks/delete.html", {
        "task": task
    })

def complete_task(request, pk):

    task = get_object_or_404(Task, id=pk)

    if request.method == "POST":
        task.completed = True
        task.completed_at = timezone.now()
        task.save()

    return redirect("home")

def task_detail(request, pk):

    task = get_object_or_404(Task, id=pk)

    return render(request, "tasks/detail.html", {"task": task})