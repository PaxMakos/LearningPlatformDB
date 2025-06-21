from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .views import authViews, courseViews, moduleViews, lessonViews, quizViews, questionViews, userProfileViews, \
    assignmentViews, userViews

urlpatterns = [
    path('login/', authViews.loginToApp, name='login'),
    path('logout/', authViews.logoutFromApp, name='logout'),
    path('register/', authViews.register, name='register'),
    path('getUser/', authViews.getUser, name='getUser'),
    path('changePassword/', authViews.changePassword, name='changePassword'),

    path('courses/', courseViews.getAllCourses, name='getCourses'),
    path('course/<int:course_id>/', courseViews.getCourse, name='getCourse'),
    path('course/create/', courseViews.createCourse, name='createCourse'),
    path('course/update/<int:course_id>/', courseViews.updateCourse, name='updateCourse'),
    path('course/delete/<int:course_id>/', courseViews.deleteCourse, name='deleteCourse'),
    path('course/<int:course_id>/modules/', courseViews.getCourseModules, name='getCourseModules'),
    path('course/<int:course_id>/quizzes/', courseViews.getCourseQuizzes, name='getCourseQuizzes'),
    path('course/<int:course_id>/elements/', courseViews.getCourseElements, name='getCourseElements'),

    path('modules/', moduleViews.getAllModules, name='getModules'),
    path('module/<int:module_id>/', moduleViews.getModule, name='getModule'),
    path('module/create/', moduleViews.createModule, name='createModule'),
    path('module/update/<int:module_id>/', moduleViews.updateModule, name='updateModule'),
    path('module/delete/<int:module_id>/', moduleViews.deleteModule, name='deleteModule'),
    path('module/<int:module_id>/lessons/', moduleViews.getModuleLessons, name='getModuleLessons'),

    path('lessons/', lessonViews.getAllLessons, name='getLessons'),
    path('lesson/<int:lesson_id>/', lessonViews.getLesson, name='getLesson'),
    path('lesson/create/', lessonViews.createLesson, name='createLesson'),
    path('lesson/update/<int:lesson_id>/', lessonViews.updateLesson, name='updateLesson'),
    path('lesson/delete/<int:lesson_id>/', lessonViews.deleteLesson, name='deleteLesson'),

    path('quizzes/', quizViews.getAllQuizzes, name='getQuizzes'),
    path('quiz/<int:quiz_id>/', quizViews.getQuiz, name='getQuiz'),
    path('quiz/create/', quizViews.createQuiz, name='createQuiz'),
    path('quiz/update/<int:quiz_id>/', quizViews.updateQuiz, name='updateQuiz'),
    path('quiz/delete/<int:quiz_id>/', quizViews.deleteQuiz, name='deleteQuiz'),
    path('quiz/<int:quiz_id>/questions/', quizViews.getQuizQuestions, name='getQuizQuestions'),

    path('questions/', questionViews.getAllQuestions, name='getQuestions'),
    path('question/<int:question_id>/', questionViews.getQuestion, name='getQuestion'),
    path('question/create/', questionViews.createQuestion, name='createQuestion'),
    path('question/update/<int:question_id>/', questionViews.updateQuestion, name='updateQuestion'),
    path('question/delete/<int:question_id>/', questionViews.deleteQuestion, name='deleteQuestion'),

    path('userProfiles/', userProfileViews.getAllUserProfiles, name='getUserProfiles'),
    path('userProfile/<int:user_profile_id>/', userProfileViews.getUserProfile, name='getUserProfile'),
    path('userProfile/create/', userProfileViews.createUserProfile, name='createUserProfile'),
    path('userProfile/update/<int:user_profile_id>/', userProfileViews.updateUserProfile, name='updateUserProfile'),
    path('userProfile/delete/<int:user_profile_id>/', userProfileViews.deleteUserProfile, name='deleteUserProfile'),
    path('userProfile/<str:username>/courses/', userProfileViews.getUserCourses, name='getUserProfileCourses'),
    path('userProfile/enroll/', userProfileViews.enrollUserInCourse, name='enrollInCourse'),
    path('userProfile/unenroll/<int:user_profile_id>/<int:course_id>/', userProfileViews.deleteUserFromCourse, name='unenrollFromCourse'),
    path('userProfile/updateProgress/<str:username>/<int:course_id>/', userProfileViews.updateUserInCourse, name='updateUserProgress'),
    path('userProfile/<str:username>/<int:course_id>/check/', userProfileViews.checkUserIsEnrolled, name='checkUserIsEnrolled'),

    path('users/<str:username>/check/', userViews.checkUserExists, name='checkUserExists'),

    path('assignments/moduleToCourse/', assignmentViews.assignModuleToCourse, name='assignModuleToCourse'),
    path('assignments/moduleToCourse/delete/<int:course_id>/<int:module_id>/', assignmentViews.deleteModuleFromCourse, name='deleteAssignment'),
    path('assignments/moduleToCourse/update/<int:course_id>/<int:module_id>/', assignmentViews.updateModuleToCourse, name='updateAssignment'),
    path('assignments/lessonToModule/', assignmentViews.assignLessonToModule, name='assignLessonToModule'),
    path('assignments/lessonToModule/delete/<int:module_id>/<int:lesson_id>/', assignmentViews.deleteLessonFromModule, name='deleteLessonAssignment'),
    path('assignments/lessonToModule/update/<int:module_id>/<int:lesson_id>/', assignmentViews.updateLessonToModule, name='updateLessonAssignment'),
    path('assignments/quizToCourse/', assignmentViews.assignQuizToCourse, name='assignQuizToCourse'),
    path('assignments/quizToCourse/delete/<int:course_id>/<int:quiz_id>/', assignmentViews.deleteQuizFromCourse, name='deleteQuizAssignment'),
    path('assignments/quizToCourse/update/<int:course_id>/<int:quiz_id>/', assignmentViews.updateQuizToCourse, name='updateQuizAssignment')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)