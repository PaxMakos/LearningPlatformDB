import json
import os

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import Lesson


@require_http_methods(["POST"])
@csrf_exempt
def createLesson(request):
    try:
        name = request.POST.get('name')
        content = request.FILES.get('content')

        if not name or not content:
            return JsonResponse({"error": "Missing fields"}, status=400)

        Lesson.objects.create(
            lesson_name=name,
            lesson_content=content
        )

        return JsonResponse({"message": "Lesson created successfully"}, status=201)
    except KeyError as e:
        return JsonResponse({"error": f"Missing field: {str(e)}"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": f"Invalid value: {str(e)}"}, status=400)
    except TypeError as e:
        return JsonResponse({"error": f"Type error: {str(e)}"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getAllLessons(request):
    try:
        lessons = Lesson.objects.all()
        lesson_list = [
            {
                "lesson_ID": lesson.lesson_ID,
                "lesson_name": lesson.lesson_name,
                "lesson_content": lesson.lesson_content.url if lesson.lesson_content else None
            }
            for lesson in lessons
        ]
        return JsonResponse(lesson_list, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getLesson(request, lesson_id):
    try:
        lesson = Lesson.objects.get(lesson_ID=lesson_id)
        lesson_data = {
            "lesson_ID": lesson.lesson_ID,
            "lesson_name": lesson.lesson_name,
            "lesson_content": lesson.lesson_content.url if lesson.lesson_content else None
        }
        return JsonResponse(lesson_data, status=200)
    except Lesson.DoesNotExist:
        return JsonResponse({"error": "Lesson not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["POST"])
@csrf_exempt
def updateLesson(request, lesson_id):
    try:
        name = request.POST.get('name')
        content = request.FILES.get('content')

        lesson = Lesson.objects.get(lesson_ID=lesson_id)

        if name:
            lesson.lesson_name = name
        if content:
            os.remove(path=lesson.lesson_content.path)

            lesson.lesson_content = content

        lesson.save()

        return JsonResponse({"message": "Lesson updated successfully"}, status=200)
    except Lesson.DoesNotExist:
        return JsonResponse({"error": "Lesson not found"}, status=404)
    except KeyError as e:
        return JsonResponse({"error": f"Missing field: {str(e)}"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": f"Invalid value: {str(e)}"}, status=400)
    except TypeError as e:
        return JsonResponse({"error": f"Type error: {str(e)}"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteLesson(request):
    try:
        lesson_id = request.POST.get('lesson_ID')
        lesson = Lesson.objects.get(lesson_ID=lesson_id)
        lesson.delete()
        return JsonResponse({"message": "Lesson deleted successfully"}, status=200)
    except Lesson.DoesNotExist:
        return JsonResponse({"error": "Lesson not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)