from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from LearningPlatformDB.models import UserProfile


@require_http_methods(["POST"])
@csrf_exempt
def loginToApp(request):
    try:
        email = request.POST['email']
        password = request.POST['password']
    except KeyError:
        return JsonResponse({'status': 'error', 'message': 'Missing email or password'})

    user = authenticate(request, username=email, password=password)
    if user is not None:
        login(request, user)
        user_profile = UserProfile.objects.get(user=user)
        return JsonResponse({
            'status': 'success',
            'body': {
                'email': email,
                'name': user_profile.user_name,
                'surname': user_profile.user_surname
            }
        })
    else:
        return JsonResponse({'status': 'error', 'message': 'Invalid username or password'})


@require_http_methods(["POST"])
@csrf_exempt
def logoutFromApp(request):
    try:
        logout(request)
        return JsonResponse({'status': 'success'})
    except:
        return JsonResponse({'status': 'error', 'message': 'Logout failed'})


@require_http_methods(["POST"])
@csrf_exempt
def register(request):
    try:
        email = request.POST['email']
        password = request.POST['password']
        name = request.POST['name']
        surname = request.POST['surname']

    except KeyError:
        return JsonResponse({'status': 'error', 'message': 'Missing username or password'})

    try:
        print("trying to save user")
        user = User.objects.create_user(username=email, password=password)
        user.save()
        print("user saved!")

        user_profile = UserProfile(user=user, user_name=name, user_surname=surname)
        user_profile.save()
        print("user profile saved!")

        return JsonResponse({
            'status': 'success',
            'body': {
                'username': email,
                'user_name': name,
                'user_surname': surname
            }
        })
    except ValidationError:
        return JsonResponse({'status': 'error', 'message': 'Invalid username or password'})
    except:
        return JsonResponse({'status': 'error', 'message': 'Registration failed'})


@require_http_methods(["GET"])
@csrf_exempt
def getUser(request):
    try:
        user = request.user
        return JsonResponse({'status': 'success', 'email': user.email})
    except:
        return JsonResponse({'status': 'error', 'message': 'User not found'})


@require_http_methods(["POST"])
@csrf_exempt
def changePassword(request):
    try:
        oldPassword = request.POST['oldPassword']
        newPassword = request.POST['newPassword']
    except KeyError:
        return JsonResponse({'status': 'error', 'message': 'Missing old or new password'})

    user = request.user
    if user.check_password(oldPassword):
        user.set_password(newPassword)
        user.save()
        return JsonResponse({'status': 'success'})
    else:
        return JsonResponse({'status': 'error', 'message': 'Invalid old password'})