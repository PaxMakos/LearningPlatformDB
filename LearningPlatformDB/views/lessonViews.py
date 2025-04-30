from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt


@require_http_methods(["POST"])
@csrf_exempt
def createLesson(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getAllLessons(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getLesson(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateLesson(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteLesson(request):
    pass