from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import CourseModule, Course, Module, Lesson, Quiz, CourseQuiz, ModuleLesson


@require_http_methods(["POST"])
@csrf_exempt
def assignModuleToCourse(request):
    try:
        course_id = request.POST.get('course_ID')
        module_id = request.POST.get('module_ID')
        order = request.POST.get('order')

        if not course_id or not module_id or not order:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course = Course.objects.get(course_ID=course_id)
        module = Module.objects.get(module_ID=module_id)

        CourseModule.objects.create(
            course=course,
            module=module,
            order_number=order
        )

        return JsonResponse({"message": "Module assigned to course successfully"}, status=201)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateModuleToCourse(request):
    try:
        course_id = request.POST.get('course_ID')
        module_id = request.POST.get('module_ID')
        order = request.POST.get('order')

        if not course_id or not module_id or not order:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course_module = CourseModule.objects.get(course__course_ID=course_id, module__module_ID=module_id)
        course_module.order_number = order
        course_module.save()

        return JsonResponse({"message": "Module updated in course successfully"}, status=200)
    except CourseModule.DoesNotExist:
        return JsonResponse({"error": "CourseModule not found"}, status=404)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)



@require_http_methods(["DELETE"])
@csrf_exempt
def deleteModuleFromCourse(request):
    try:
        course_id = request.POST.get('course_ID')
        module_id = request.POST.get('module_ID')

        if not course_id or not module_id:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course_module = CourseModule.objects.get(course__course_ID=course_id, module__module_ID=module_id)
        course_module.delete()

        return JsonResponse({"message": "Module removed from course successfully"}, status=200)
    except CourseModule.DoesNotExist:
        return JsonResponse({"error": "CourseModule not found"}, status=404)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["POST"])
@csrf_exempt
def assignLessonToModule(request):
    try:
        module_id = request.POST.get('module_ID')
        lesson_id = request.POST.get('lesson_ID')
        order = request.POST.get('order')

        if not module_id or not lesson_id or not order:
            return JsonResponse({"error": "Missing fields"}, status=400)

        module = Module.objects.get(module_ID=module_id)
        lesson = Lesson.objects.get(lesson_ID=lesson_id)

        ModuleLesson.objects.create(
            module=module,
            lesson=lesson,
            order_number=order
        )

        return JsonResponse({"message": "Lesson assigned to module successfully"}, status=201)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Lesson.DoesNotExist:
        return JsonResponse({"error": "Lesson not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateLessonToModule(request):
    try:
        module_id = request.POST.get('module_ID')
        lesson_id = request.POST.get('lesson_ID')
        order = request.POST.get('order')

        if not module_id or not lesson_id or not order:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course_module = ModuleLesson.objects.get(module__module_ID=module_id, lesson__lesson_ID=lesson_id)
        course_module.order_number = order
        course_module.save()

        return JsonResponse({"message": "Lesson updated in module successfully"}, status=200)
    except ModuleLesson.DoesNotExist:
        return JsonResponse({"error": "CourseModule not found"}, status=404)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Lesson.DoesNotExist:
        return JsonResponse({"error": "Lesson not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteLessonFromModule(request):
    try:
        module_id = request.POST.get('module_ID')
        lesson_id = request.POST.get('lesson_ID')

        if not module_id or not lesson_id:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course_module = ModuleLesson.objects.get(module__module_ID=module_id, lesson__lesson_ID=lesson_id)
        course_module.delete()

        return JsonResponse({"message": "Lesson removed from module successfully"}, status=200)
    except CourseModule.DoesNotExist:
        return JsonResponse({"error": "CourseModule not found"}, status=404)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Lesson.DoesNotExist:
        return JsonResponse({"error": "Lesson not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["POST"])
@csrf_exempt
def assignQuizToCourse(request):
    try:
        course_id = request.POST.get('course_ID')
        quiz_id = request.POST.get('quiz_ID')
        order = request.POST.get('order')

        if not course_id or not quiz_id or not order:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course = Course.objects.get(course_ID=course_id)
        quiz = Quiz.objects.get(quiz_ID=quiz_id)

        CourseQuiz.objects.create(
            course=course,
            quiz=quiz,
            order_number=order
        )

        return JsonResponse({"message": "Quiz assigned to course successfully"}, status=201)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Quiz.DoesNotExist:
        return JsonResponse({"error": "Quiz not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@require_http_methods(["PUT"])
@csrf_exempt
def updateQuizToCourse(request):
    try:
        course_id = request.POST.get('course_ID')
        quiz_id = request.POST.get('quiz_ID')
        order = request.POST.get('order')

        if not course_id or not quiz_id or not order:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course_quiz = CourseQuiz.objects.get(course__course_ID=course_id, quiz__quiz_ID=quiz_id)
        course_quiz.order_number = order
        course_quiz.save()

        return JsonResponse({"message": "Quiz updated in course successfully"}, status=200)
    except CourseQuiz.DoesNotExist:
        return JsonResponse({"error": "CourseQuiz not found"}, status=404)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Quiz.DoesNotExist:
        return JsonResponse({"error": "Quiz not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@require_http_methods(["DELETE"])
@csrf_exempt
def deleteQuizFromCourse(request):
    try:
        course_id = request.POST.get('course_ID')
        quiz_id = request.POST.get('quiz_ID')

        if not course_id or not quiz_id:
            return JsonResponse({"error": "Missing fields"}, status=400)

        course_quiz = CourseQuiz.objects.get(course__course_ID=course_id, quiz__quiz_ID=quiz_id)
        course_quiz.delete()

        return JsonResponse({"message": "Quiz removed from course successfully"}, status=200)
    except CourseQuiz.DoesNotExist:
        return JsonResponse({"error": "CourseQuiz not found"}, status=404)
    except Course.DoesNotExist:
        return JsonResponse({"error": "Course not found"}, status=404)
    except Quiz.DoesNotExist:
        return JsonResponse({"error": "Quiz not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)