from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Course)
admin.site.register(Module)
admin.site.register(Lesson)
admin.site.register(Quiz)
admin.site.register(QuizQuestion)
admin.site.register(CourseModule)
admin.site.register(ModuleLesson)
admin.site.register(UserProfile)
admin.site.register(Enrollment)