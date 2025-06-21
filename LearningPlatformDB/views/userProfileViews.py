from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Count
from datetime import date
import json

from LearningPlatformDB.models import UserProfile, Course, Enrollment, Module, CourseModule, ModuleLesson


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

        UserProfile(
            user = User.objects.get(username = username),
            profile_picture = profile_picture,
            user_name = user_name,
            user_surname = user_surname
        ).save()

        return JsonResponse({"message": "User profile created successfully"}, status=201)
    except KeyError as e:
        return JsonResponse({"error": f"Missing field: {str(e)}"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": f"Invalid value: {str(e)}"}, status=400)
    except TypeError as e:
        return JsonResponse({"error": f"Type error: {str(e)}"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getAllUserProfiles(request):
    try:
        user_profiles = UserProfile.objects.all()
        user_profile_list = [
            {
                "userProfile_ID": user_profile.userProfile_ID,
                "user_name": user_profile.user_name,
                "user_surname": user_profile.user_surname,
                "profile_picture": user_profile.profile_picture.url if user_profile.profile_picture else None
            }
            for user_profile in user_profiles
        ]
        return JsonResponse(user_profile_list, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getUserProfile(request):
    try:
        user_id = request.GET.get('userProfile_ID')
        user_profile = UserProfile.objects.get(user_ID=user_id)
        user_profile_data = {
            "userProfile_ID": user_profile.userProfile_ID,
            "user_name": user_profile.user_name,
            "user_surname": user_profile.user_surname,
            "profile_picture": user_profile.profile_picture.url if user_profile.profile_picture else None
        }
        return JsonResponse(user_profile_data, status=200)
    except UserProfile.DoesNotExist:
        return JsonResponse({"error": "User profile not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateUserProfile(request):
    try:
        userProfile_id = request.POST.get('userProfile_ID')
        user_profile = UserProfile.objects.get(userProfile_ID=userProfile_id)

        user_name = request.POST.get('user_name')
        user_surname = request.POST.get('user_surname')
        profile_picture = request.FILES.get('profile_picture')

        if profile_picture:
            user_profile.profile_picture = profile_picture
        if user_name:
            user_profile.user_name = user_name
        if user_surname:
            user_profile.user_surname = user_surname

        user_profile.save()

        return JsonResponse({"message": "User profile updated successfully"}, status=200)
    except KeyError as e:
        return JsonResponse({"error": f"Missing field: {str(e)}"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": f"Invalid value: {str(e)}"}, status=400)
    except TypeError as e:
        return JsonResponse({"error": f"Type error: {str(e)}"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteUserProfile(request):
    try:
        userProfile_id = request.POST.get('userProfile_ID')
        user_profile = UserProfile.objects.get(userProfile_ID=userProfile_id)
        user_profile.delete()
        return JsonResponse({"message": "User profile deleted successfully"}, status=200)
    except UserProfile.DoesNotExist:
        return JsonResponse({"error": "User profile not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["POST"])
@csrf_exempt
def enrollUserInCourse(request):
    try:
        username = request.POST.get('username')
        course_id = request.POST.get('course_ID')

        if not username or not course_id:
            return JsonResponse({"error": "Missing fields"}, status=400)

        enrollment_date = date.today()
        user = User.objects.get(username=username)
        userProfile = UserProfile.objects.get(user=user)
        course = Course.objects.get(course_ID=course_id)

        Enrollment(
            user=userProfile,
            course=course,
            enrollment_date=enrollment_date,
            user_progress=0,
            user_progress_details="{}"
        ).save()

        return JsonResponse({"message": "User enrolled in course successfully"}, status=201)
    except KeyError as e:
        return JsonResponse({"error": f"Missing field: {str(e)}"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": f"Invalid value: {str(e)}"}, status=400)
    except TypeError as e:
        return JsonResponse({"error": f"Type error: {str(e)}"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateUserInCourse(request, username, course_id):
    try:
        user = User.objects.get(username=username)
        userProfile = UserProfile.objects.get(user=user)
        try:
            data = json.loads(request.body)
            user_progress = int(data.get('user_progress', 0))
        except (ValueError, TypeError):
            user_progress = 0
        print(user_progress)
        user_progress_details = request.POST.get('user_progress_details', "{}")

        enrollment = Enrollment.objects.get(user__userProfile_ID=userProfile.userProfile_ID, course__course_ID=course_id)

        if user_progress:
            enrollment.user_progress = user_progress
        if user_progress_details:
            enrollment.user_progress_details = user_progress_details

        enrollment.save()

        return JsonResponse({"message": "User progress updated successfully"}, status=200)
    except Enrollment.DoesNotExist:
        return JsonResponse({"error": "Enrollment not found"}, status=404)
    except KeyError as e:
        return JsonResponse({"error": f"Missing field: {str(e)}"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": f"Invalid value: {str(e)}"}, status=400)
    except TypeError as e:
        return JsonResponse({"error": f"Type error: {str(e)}"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["DELETE"])
@csrf_exempt
def deleteUserFromCourse(request):
    try:
        userProfile_id = request.POST.get('userProfile_ID')
        course_id = request.POST.get('course_ID')
        enrollment = Enrollment.objects.get(user__userProfile_ID=userProfile_id, course__course_ID=course_id)
        enrollment.delete()
        return JsonResponse({"message": "User unenrolled from course successfully"}, status=200)
    except Enrollment.DoesNotExist:
        return JsonResponse({"error": "Enrollment not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getUserCourses(request, username):
    try:
        user = User.objects.get(username=username)
        userProfile = UserProfile.objects.get(user=user)
        enrollments = Enrollment.objects.filter(user=userProfile)
        courses = [
            {
                "course_ID": enrollment.course.course_ID,
                "course_name": enrollment.course.course_name,
                "lesson_count": get_lesson_count(enrollment.course.course_ID),
                "enrollment_date": enrollment.enrollment_date,
                "user_progress": enrollment.user_progress,
                "user_progress_percent": (100 * enrollment.user_progress // get_lesson_count(enrollment.course.course_ID) if get_lesson_count(enrollment.course.course_ID) > 0 else 0),
                "user_progress_details": enrollment.user_progress_details
            }
            for enrollment in enrollments
        ]
        return JsonResponse(courses, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@require_http_methods(["GET"])
@csrf_exempt
def checkUserIsEnrolled(request, username, course_id):
    try:
        user = User.objects.get(username=username)
        userProfile = UserProfile.objects.get(user=user)
        enrollments = Enrollment.objects.filter(user=userProfile)
        course_ids = [enrollment.course.course_ID for enrollment in enrollments]
        if course_id in course_ids:
            enrollment = enrollments.filter(course=course_id).first()
            return JsonResponse({
                "enrolled": True,
                "progress": enrollment.user_progress,
                "progress_percentage": (100 * enrollment.user_progress // get_lesson_count(enrollment.course.course_ID) if get_lesson_count(enrollment.course.course_ID) > 0 else 0),
            })
        else:
            return JsonResponse({
                "enrolled": False
            })
    except Exception as e:
        return JsonResponse({
            "error": e
        })


def get_lesson_count(course_id):
    lesson_count = ModuleLesson.objects.filter(
        module__in=CourseModule.objects.filter(course__course_ID=course_id).values('module')
    ).count()
    return lesson_count
