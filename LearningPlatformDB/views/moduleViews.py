from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt


@require_http_methods(["POST"])
@csrf_exempt
def createModule(request):
    pass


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