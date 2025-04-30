from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

@require_http_methods(["POST"])
@csrf_exempt
def assignModuleToCourse(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateModuleToCourse(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteModuleFromCourse(request):
    pass


@require_http_methods(["POST"])
@csrf_exempt
def assignLessonToModule(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateLessonToModule(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteLessonFromModule(request):
    pass


@require_http_methods(["POST"])
@csrf_exempt
def assignQuizToCourse(request):
    pass

@require_http_methods(["PUT"])
@csrf_exempt
def updateQuizToCourse(request):
    pass

@require_http_methods(["DELETE"])
@csrf_exempt
def deleteQuizFromCourse(request):
    pass