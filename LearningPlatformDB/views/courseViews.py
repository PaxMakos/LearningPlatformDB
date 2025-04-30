from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import Course


@require_http_methods(["POST"])
@csrf_exempt
def createCourse(request):
    try:
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        practical = True if request.POST.get('practical') == 'true' else False
        practical_location = ""
        if practical:
            practical_location = request.POST.get('practical_location')

        Course.objects.create(
            course_name=name,
            course_description=description,
            course_price=price,
            course_practical=practical,
            course_practical_location=practical_location
        )

        return JsonResponse({"message": "Course created successfully"}, status=201)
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
def getAllCourses(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getCourse(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateCourse(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteCourse(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getCourseModules(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getCourseQuizzes(request):
    pass