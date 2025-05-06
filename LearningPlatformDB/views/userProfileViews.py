from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt


@require_http_methods(["POST"])
@csrf_exempt
def createUserProfile(request):
    try:
        username = request.POST.get('username')
        profile_picture = request.FILES.get('profile_picture')
        user_name = request.POST.get('user_name')
        user_surname = request.POST.get('user_surname')

        if not username:
            return JsonResponse({"error": "Missing fields"}, status=400)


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


