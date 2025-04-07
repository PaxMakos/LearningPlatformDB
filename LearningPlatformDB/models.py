from django.db import models

# Create your models here.
class Course(models.Model):
    course_name = models.CharField(max_length=100)
    course_description = models.TextField()
    course_code = models.CharField(max_length=10, unique=True)
    course_price = models.DecimalField(max_digits=10, decimal_places=2)
    course_practical = models.BooleanField(default=False)
    course_practical_location = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.course_name


class Module(models.Model):
    module_name = models.CharField(max_length=100)
    module_description = models.TextField()

    def __str__(self):
        return self.module_name


class Lesson(models.Model):
    lesson_name = models.CharField(max_length=100)
    lesson_content = models.TextField()

    def __str__(self):
        return self.lesson_name


class Quiz(models.Model):
    quiz_name = models.CharField(max_length=100)
    quiz_description = models.TextField()
    quiz_code = models.CharField(max_length=10, unique=True)
    quiz_questions = models.IntegerField(default=0)
    quiz_pass_mark = models.IntegerField(default=0)

    def __str__(self):
        return self.quiz_name


class QuizQuestion(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question_text = models.TextField()
    answer_choices = models.JSONField()  # Store answer choices as JSON
    correct_answer = models.CharField(max_length=100)

    def __str__(self):
        return f"Question for {self.quiz}: {self.question_text}"


class CourseModule(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.course} - {self.module}"


class ModuleLesson(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.module} - {self.lesson}"


class UserProfile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    user_name = models.CharField(max_length=100, null=True, blank=True)
    user_surname = models.CharField(max_length=100, null=True, blank=True)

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