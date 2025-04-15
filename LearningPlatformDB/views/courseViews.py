from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt


@require_http_methods(["PUT"])
@csrf_exempt
def createCourse(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getAllCourses(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getCourse(request):
    pass


@require_http_methods(["POST"])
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