from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt


@require_http_methods(["PUT"])
@csrf_exempt
def createQuiz(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getAllQuizzes(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getQuiz(request):
    pass


@require_http_methods(["POST"])
@csrf_exempt
def updateQuiz(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteQuiz(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getQuizQuestions(request):
    pass