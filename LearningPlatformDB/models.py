import os

from django.db import models


class Course(models.Model):
    course_ID = models.IntegerField(unique=True, null=True, blank=True)
    course_name = models.CharField(max_length=100)
    course_description = models.TextField()
    course_price = models.DecimalField(max_digits=10, decimal_places=2)
    course_practical = models.BooleanField(default=False)
    course_practical_location = models.CharField(max_length=100, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.course_ID:
            last_course = Course.objects.order_by('course_ID').last()
            self.course_ID = (last_course.course_ID + 1) if last_course else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.course_name


class Module(models.Model):
    module_ID = models.IntegerField(unique=True, null=True, blank=True)
    module_name = models.CharField(max_length=100)
    module_description = models.TextField()

    def save(self, *args, **kwargs):
        if not self.module_ID:
            last_module = Module.objects.order_by('module_ID').last()
            self.module_ID = (last_module.module_ID + 1) if last_module else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.module_name

def lessonUploadTo(instance, filename):
    return f"lessons/{instance.lesson_ID}/{filename}"

class Lesson(models.Model):
    lesson_ID = models.IntegerField(unique=True, null=True, blank=True)
    lesson_name = models.CharField(max_length=100)
    lesson_content = models.FileField(upload_to=lessonUploadTo)

    def save(self, *args, **kwargs):
        if not self.lesson_ID:
            last_lesson = Lesson.objects.order_by('lesson_ID').last()
            self.lesson_ID = (last_lesson.lesson_ID + 1) if last_lesson else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.lesson_name


class Quiz(models.Model):
    quiz_ID = models.IntegerField(unique=True, null=True, blank=True)
    quiz_name = models.CharField(max_length=100)
    quiz_description = models.TextField()
    quiz_questions = models.IntegerField(default=0)
    quiz_pass_mark = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.quiz_ID:
            last_quiz = Quiz.objects.order_by('quiz_ID').last()
            self.quiz_ID = (last_quiz.quiz_ID + 1) if last_quiz else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.quiz_name


class QuizQuestion(models.Model):
    question_ID = models.IntegerField(unique=True, null=True, blank=True)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question_text = models.TextField()
    answer_choices = models.JSONField()  # Store answer choices as JSON
    correct_answer = models.CharField(max_length=100)

    def save(self, *args, **kwargs):
        if not self.question_ID:
            last_question = QuizQuestion.objects.order_by('question_ID').last()
            self.question_ID = (last_question.question_ID + 1) if last_question else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Question for {self.quiz}: {self.question_text}"


class CourseQuiz(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    order_number = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.course} - {self.quiz}"


class CourseModule(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    order_number = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.course} - {self.module}"


class ModuleLesson(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    order_number = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.module} - {self.lesson}"


def profileUploadTo(instance, filename):
    return f"profile_pictures/{instance.user.username}/{filename}"

class UserProfile(models.Model):
    userProfile_ID = models.IntegerField(unique=True, null=True, blank=True)
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to=profileUploadTo, null=True, blank=True)
    user_name = models.CharField(max_length=100, null=True, blank=True)
    user_surname = models.CharField(max_length=100, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.userProfile_ID:
            last_user = UserProfile.objects.order_by('userProfile_ID').last()
            self.user_ID = (last_user.userProfile_ID + 1) if last_user else 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username}'s Profile"


class Enrollment(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateField(auto_now_add=True)
    user_progress = models.IntegerField(default=0)
    user_progress_details = models.JSONField()

    def __str__(self):
        return f"{self.user} enrolled in {self.course}"