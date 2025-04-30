from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt


@require_http_methods(["POST"])
@csrf_exempt
def createUserProfile(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getAllUserProfiles(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getUserProfile(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateUserProfile(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteUserProfile(request):
    pass


@require_http_methods(["POST"])
@csrf_exempt
def enrollUserInCourse(request):
    pass


@require_http_methods(["PUT"])
@csrf_exempt
def updateUserInCourse(request):
    pass


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteUserFromCourse(request):
    pass


@require_http_methods(["GET"])
@csrf_exempt
def getUserCourses(request):
    pass


