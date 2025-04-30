from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import Module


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
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getModule(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateModule(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteModule(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getModuleLessons(request):
    pass