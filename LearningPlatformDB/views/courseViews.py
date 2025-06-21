import decimal
import json

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import Course, CourseModule, CourseQuiz


@require_http_methods(["POST"])
@csrf_exempt
def createCourse(request):
    try:
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = float(request.POST.get('price'))
        practical = True if request.POST.get('practical') == 'true' else False
        practical_location = ""
        if practical:
            practical_location = request.POST.get('practical_location')

        if not name or not description or price < 0:
            raise KeyError("Invalid input data")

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
    try:
        courses = Course.objects.all()
        course_list = [
            {
                "course_ID": course.course_ID,
                "course_name": course.course_name,
                "course_description": course.course_description,
                "course_price": str(course.course_price),
                "course_practical": course.course_practical,
                "course_practical_location": course.course_practical_location
            }
            for course in courses
        ]
        return JsonResponse(course_list, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getCourse(request, course_id):
    try:
        course = Course.objects.get(course_ID=course_id)
        course_data = {
            "course_ID": course.course_ID,
            "course_name": course.course_name,
            "course_description": course.course_description,
            "course_price": str(course.course_price),
            "course_practical": course.course_practical,
            "course_practical_location": course.course_practical_location
        }
        return JsonResponse(course_data, status=200)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateCourse(request, course_id):
    try:
        course = Course.objects.get(course_ID=course_id)

        data = json.loads(request.body)

        name = data.get('name')
        description = data.get('description')
        price = data.get('price')
        practical = data.get('practical')
        practical_location = data.get('practical_location')

        if name:
            course.course_name = name
        if description:
            course.course_description = description
        if price:
            course.course_price = price
        if practical is not None:
            course.course_practical = practical
        if practical_location:
            course.course_practical_location = practical_location

        course.save()

        return JsonResponse({"message": "Course updated successfully"}, status=200)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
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
def deleteCourse(request, course_id):
    try:
        course = Course.objects.get(course_ID=course_id)
        course.delete()
        return JsonResponse({"message": "Course deleted successfully"}, status=200)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getCourseModules(request, course_id):
    try:
        course = Course.objects.get(course_ID=course_id)
        courseModules = CourseModule.objects.filter(course=course).order_by('order_number')

        module_list = [
            {
                "module_ID": courseModule.module.module_ID,
                "module_name": courseModule.module.module_name,
                "order_number": courseModule.order_number
            }
            for courseModule in courseModules
        ]

        return JsonResponse(module_list, safe=False, status=200)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getCourseQuizzes(request, course_id):
    try:
        course = Course.objects.get(course_ID=course_id)
        courseQuizzes = CourseQuiz.objects.filter(course=course).order_by('order_number')

        quiz_list = [
            {
                "quiz_ID": courseQuiz.quiz.quiz_ID,
                "quiz_name": courseQuiz.quiz.quiz_name,
                "order_number": courseQuiz.order_number
            }
            for courseQuiz in courseQuizzes
        ]

        return JsonResponse(quiz_list, safe=False, status=200)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getCourseElements(request, course_id):
    try:
        course = Course.objects.get(course_ID=course_id)
        courseModules = CourseModule.objects.filter(course=course).order_by('order_number')
        courseQuizzes = CourseQuiz.objects.filter(course=course).order_by('order_number')

        elements = []

        for courseModule in courseModules:
            elements.append({
                "id": courseModule.module.module_ID,
                "name": courseModule.module.module_name,
                "quiz": False,
                "order_number": courseModule.order_number
            })

        for courseQuiz in courseQuizzes:
            elements.append({
                "id": courseQuiz.quiz.quiz_ID,
                "name": courseQuiz.quiz.quiz_name,
                "quiz": True,
                "order_number": courseQuiz.order_number
            })

        return JsonResponse(elements, safe=False, status=200)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)