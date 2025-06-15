# views.py
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
@require_GET
def checkUserExists(request, username):
    print("boooooo")# <- this must match the URLconf
    try:
        user = User.objects.get(username=username)
        return JsonResponse({
            "exists": True,
            "user": {
                "id": user.id,
                "email": user.username,
                "first_name": user.first_name,
                "last_name": user.last_name,
            }
        })
    except User.DoesNotExist:
        print("no such user")
        return JsonResponse({ "exists": False })
