import json
import logging
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt

from tasks.custom_auth import auth_required_custom
from .db_connection import (
    create_task, delete_task, update_task, get_tasks, get_task_by_id
)
from django.contrib.auth.decorators import login_required


logger = logging.getLogger(__name__)

def task_list_view(request):
    tasks = get_tasks()
    return render(request, "task/task_list.html", {"tasks": tasks})

def access_denied_view(request):
    return render(request, "task/access_denied.html")

@auth_required_custom
def add_task_view(request):   
    if request.method == "POST":
        create_task(
            request.POST["title"],
            request.POST.get("description"),
            request.POST.get("due_date")
        )
        return redirect("/")
    return render(request, "task/add_task.html")

def edit_task_view(request, task_id):

    task = get_task_by_id(task_id)
    if not task:
        return redirect("/")

    if request.method == "POST":
        update_task(
            task_id,
            request.POST["title"],
            request.POST.get("description"),
            request.POST.get("due_date"),
            request.POST.get("status")
        )
        return redirect("/")

    return render(request, "task/edit_task.html", {"task": task})


def delete_task_view(request, task_id):
    if request.method == "POST":
        delete_task(task_id)
    return redirect("/")


@auth_required_custom
@csrf_exempt
def task_api(request):
    try:
        if request.method == "POST":
            data = json.loads(request.body)
            create_task(
                data["title"],
                data.get("description"),
                data.get("due_date")
            )
            return JsonResponse({"message": "Task created"}, status=201)

        if request.method == "GET":
            return JsonResponse(get_tasks(), safe=False)

        return JsonResponse({"error": "Method not allowed"}, status=405)

    except Exception as e:
        logger.error(str(e))
        return JsonResponse({"error": str(e)}, status=500)
    
@auth_required_custom
@csrf_exempt
def task_update_api(request, task_id):
    try:
        if request.method != "PUT":
            return JsonResponse({"error": "Method not allowed"}, status=405)

        task = get_task_by_id(task_id)
        if not task:
            return JsonResponse({"error": "Task not found"}, status=404)

        data = json.loads(request.body)

        update_task(
            task_id,
            data.get("title", task["title"]),
            data.get("description", task["description"]),
            data.get("due_date", task["due_date"]),
            data.get("status", task["status"])
        )

        return JsonResponse({"message": "Task updated"})

    except Exception as e:
        logger.error(str(e))
        return JsonResponse({"error": str(e)}, status=500)
