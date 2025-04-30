from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt


@require_http_methods(["POST"])
@csrf_exempt
def createQuestion(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getAllQuestions(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getQuestion(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateQuestion(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteQuestion(request):
    pass