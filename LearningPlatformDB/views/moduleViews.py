from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import Module, ModuleLesson


@require_http_methods(["POST"])
@csrf_exempt
def createModule(request):
    try:
        name = request.POST.get('name')
        description = request.POST.get('description')

        Module.objects.create(
            module_name=name,
            module_description=description
        )

        return JsonResponse({"message": "Module created successfully"}, status=201)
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
def getAllModules(request):
    try:
        modules = Module.objects.all()
        module_list = [
            {
                "module_ID": module.module_ID,
                "module_name": module.module_name,
                "module_description": module.module_description
            }
            for module in modules
        ]
        return JsonResponse(module_list, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getModule(request):
    try:
        module_id = request.GET.get('module_ID')
        module = Module.objects.get(module_ID=module_id)
        module_data = {
            "module_ID": module.module_ID,
            "module_name": module.module_name,
            "module_description": module.module_description
        }
        return JsonResponse(module_data, status=200)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateModule(request):
    try:
        module_id = request.POST.get('module_ID')
        name = request.POST.get('name')
        description = request.POST.get('description')

        module = Module.objects.get(module_ID=module_id)

        if name:
            module.module_name = name
        if description:
            module.module_description = description

        module.save()

        return JsonResponse({"message": "Module updated successfully"}, status=200)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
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
def deleteModule(request):
    try:
        module_id = request.POST.get('module_ID')
        module = Module.objects.get(module_ID=module_id)
        module.delete()
        return JsonResponse({"message": "Module deleted successfully"}, status=200)
    except Module.DoesNotExist:
        return JsonResponse({"error": "Module not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getModuleLessons(request):
    try:
        module = request.GET.get('module_ID')
        moduleLessons = ModuleLesson.objects.filter(module=module)

        moduleLesson_list = [
            {
                "lesson_ID": lesson.lesson.lesson_ID,
                "lesson_name": lesson.lesson.lesson_name,
                "order_number": lesson.order_number
            }
            for lesson in moduleLessons
        ]
        return JsonResponse(moduleLesson_list, safe=False, status=200)
    except ModuleLesson.DoesNotExist:
        return JsonResponse({"error": "ModuleLesson not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)