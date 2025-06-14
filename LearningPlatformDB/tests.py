import datetime

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from LearningPlatformDB.models import Course, CourseQuiz, ModuleLesson, CourseModule, Module, Lesson, Quiz, QuizQuestion


class AuthViewsTestCase(TestCase):
    def setUp(self):
        self.username = 'testuser'
        self.password = 'testpassword'
        self.user = User.objects.create_user(username=self.username, password=self.password)

    def test_login_success(self):
        response = self.client.post(reverse('login'), {'username': self.username, 'password': self.password})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'success'})

    def test_login_failure(self):
        response = self.client.post(reverse('login'), {'username': self.username, 'password': 'wrongpassword'})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'error', 'message': 'Invalid username or password'})

    def test_login_missing_fields(self):
        response = self.client.post(reverse('login'), {'username': self.username, 'password': ''})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'error', 'message': 'Invalid username or password'})

    def test_logout_success(self):
        self.client.login(username='testuser', password='testpassword')
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'success'})

    def test_register_success(self):
        response = self.client.post(reverse('register'), {'username': 'newuser', 'password': 'newpassword'})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'success'})
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_register_missing_fields(self):
        response = self.client.post(reverse('register'), {'username': '', 'password': 'newpassword'})
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'error', 'message': 'Registration failed'})


class CourseViewsTestCase(TestCase):
    def setUp(self):
        self.course = Course.objects.create(
            course_name="Test Course",
            course_description="Test Description",
            course_price=100.0,
            course_practical=False
        )

    def test_create_course_success(self):
        response = self.client.post(reverse('createCourse'), {
            'name': 'New Course',
            'description': 'New Description',
            'price': 200.0,
            'practical': 'false'
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Course created successfully"})
        self.assertTrue(Course.objects.filter(course_name='New Course').exists())

    def test_create_course_missing_fields(self):
        response = self.client.post(reverse('createCourse'), {
            'name': '',
            'description': 'New Description',
            'price': 200.0
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_get_all_courses(self):
        response = self.client.get(reverse('getCourses'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_get_course_success(self):
        response = self.client.get(reverse('getCourse', args=[self.course.course_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['course_name'], self.course.course_name)

    def test_get_course_not_found(self):
        response = self.client.get(reverse('getCourse', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Course not found"})

    def test_update_course_success(self):
        response = self.client.put(reverse('updateCourse', args=[self.course.course_ID]), {
            'name': 'Updated Course',
            'description': 'Updated Description',
            'price': 300.0
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Course updated successfully"})
        self.course.refresh_from_db()
        self.assertEqual(self.course.course_name, 'Updated Course')

    def test_update_course_not_found(self):
        response = self.client.put(reverse('updateCourse', args=[999]), {
            'name': 'Updated Course'
        }, content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Course not found"})

    def test_delete_course_success(self):
        response = self.client.delete(reverse('deleteCourse', args=[self.course.course_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Course deleted successfully"})
        self.assertFalse(Course.objects.filter(course_ID=self.course.course_ID).exists())

    def test_delete_course_not_found(self):
        response = self.client.delete(reverse('deleteCourse', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Course not found"})


class AssignmentViewsTestCase(TestCase):
    def setUp(self):
        self.course = Course.objects.create(
            course_ID=1,
            course_name="Test Course",
            course_description="Description",
            course_price=100.0
        )
        self.module = Module.objects.create(
            module_ID=1,
            module_name="Test Module",
            module_description="Description"
        )
        self.lesson = Lesson.objects.create(
            lesson_ID=1,
            lesson_name="Test Lesson",
            lesson_content=None
        )
        self.quiz = Quiz.objects.create(
            quiz_ID=1,
            quiz_name="Test Quiz",
            quiz_description="Description"
        )

    def test_assign_module_to_course_success(self):
        response = self.client.post(reverse('assignModuleToCourse'), {
            'course_ID': self.course.course_ID,
            'module_ID': self.module.module_ID,
            'order': 1
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Module assigned to course successfully"})
        self.assertTrue(CourseModule.objects.filter(course=self.course, module=self.module).exists())

    def test_assign_module_to_course_missing_fields(self):
        response = self.client.post(reverse('assignModuleToCourse'), {})
        self.assertEqual(response.status_code, 400)
        self.assertJSONEqual(response.content, {"error": "Missing fields"})

    def test_update_module_to_course_success(self):
        CourseModule.objects.create(course=self.course, module=self.module, order_number=1)
        response = self.client.put(reverse('updateAssignment', args=[self.module.module_ID, self.lesson.lesson_ID]), {
            'course_ID': self.course.course_ID,
            'module_ID': self.module.module_ID,
            'order': 2
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Module updated in course successfully"})
        self.assertEqual(CourseModule.objects.get(course=self.course, module=self.module).order_number, 2)

    def test_delete_module_from_course_success(self):
        assignment = CourseModule.objects.create(course=self.course, module=self.module, order_number=1)
        response = self.client.delete(reverse('deleteAssignment', args=[self.course.course_ID, self.module.module_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Module removed from course successfully"})
        self.assertFalse(CourseModule.objects.filter(course=self.course, module=self.module).exists())

    def test_assign_lesson_to_module_success(self):
        response = self.client.post(reverse('assignLessonToModule'), {
            'module_ID': self.module.module_ID,
            'lesson_ID': self.lesson.lesson_ID,
            'order': 1
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Lesson assigned to module successfully"})
        self.assertTrue(ModuleLesson.objects.filter(module=self.module, lesson=self.lesson).exists())

    def test_update_lesson_to_module_success(self):
        ModuleLesson.objects.create(module=self.module, lesson=self.lesson, order_number=1)
        response = self.client.put(reverse('updateLessonAssignment', args=[self.module.module_ID, self.lesson.lesson_ID]), {
            'module_ID': self.module.module_ID,
            'lesson_ID': self.lesson.lesson_ID,
            'order': 2
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Lesson updated in module successfully"})
        self.assertEqual(ModuleLesson.objects.get(module=self.module, lesson=self.lesson).order_number, 2)

    def test_delete_lesson_from_module_success(self):
        assignment = ModuleLesson.objects.create(module=self.module, lesson=self.lesson, order_number=1)
        response = self.client.delete(reverse('deleteLessonAssignment', args=[self.module.module_ID, self.lesson.lesson_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Lesson removed from module successfully"})
        self.assertFalse(ModuleLesson.objects.filter(module=self.module, lesson=self.lesson).exists())

    def test_assign_quiz_to_course_success(self):
        response = self.client.post(reverse('assignQuizToCourse'), {
            'course_ID': self.course.course_ID,
            'quiz_ID': self.quiz.quiz_ID,
            'order': 1
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Quiz assigned to course successfully"})
        self.assertTrue(CourseQuiz.objects.filter(course=self.course, quiz=self.quiz).exists())

    def test_update_quiz_to_course_success(self):
        CourseQuiz.objects.create(course=self.course, quiz=self.quiz, order_number=1)
        response = self.client.put(reverse('updateQuizAssignment', args=[self.module.module_ID, self.quiz.quiz_ID]), {
            'course_ID': self.course.course_ID,
            'quiz_ID': self.quiz.quiz_ID,
            'order': 2
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Quiz updated in course successfully"})
        self.assertEqual(CourseQuiz.objects.get(course=self.course, quiz=self.quiz).order_number, 2)

    def test_delete_quiz_from_course_success(self):
        assignment = CourseQuiz.objects.create(course=self.course, quiz=self.quiz, order_number=1)
        response = self.client.delete(reverse('deleteQuizAssignment', args=[self.course.course_ID, self.quiz.quiz_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Quiz removed from course successfully"})
        self.assertFalse(CourseQuiz.objects.filter(course=self.course, quiz=self.quiz).exists())


class LessonViewsTestCase(TestCase):
    def setUp(self):
        self.lesson = Lesson.objects.create(
            lesson_ID=1,
            lesson_name="Test Lesson",
            lesson_content=SimpleUploadedFile("test.txt", b"Test content")
        )

    def test_create_lesson_success(self):
        content = SimpleUploadedFile("new_lesson.txt", b"New lesson content")
        response = self.client.post(reverse('createLesson'), {
            'name': 'New Lesson',
            'content': content
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Lesson created successfully"})
        self.assertTrue(Lesson.objects.filter(lesson_name='New Lesson').exists())

    def test_create_lesson_missing_fields(self):
        response = self.client.post(reverse('createLesson'), {
            'name': '',
            'content': ''
        })
        self.assertEqual(response.status_code, 400)
        self.assertJSONEqual(response.content, {"error": "Missing fields"})

    def test_get_all_lessons(self):
        response = self.client.get(reverse('getLessons'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_get_lesson_success(self):
        response = self.client.get(reverse('getLesson', args=[self.lesson.lesson_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['lesson_name'], self.lesson.lesson_name)

    def test_get_lesson_not_found(self):
        response = self.client.get(reverse('getLesson', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Lesson not found"})

    def test_update_lesson_success(self):
        new_content = SimpleUploadedFile("updated_lesson.txt", b"Updated lesson content")
        response = self.client.post(reverse('updateLesson', args=[self.lesson.lesson_ID]), {
            'name': 'Updated Lesson',
            'content': new_content
        })
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Lesson updated successfully"})
        self.lesson.refresh_from_db()
        self.assertEqual(self.lesson.lesson_name, 'Updated Lesson')

    def test_update_lesson_not_found(self):
        response = self.client.post(reverse('updateLesson', args=[999]), {
            'name': 'Updated Lesson',
            'content': ''
        })
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Lesson not found"})

    def test_delete_lesson_success(self):
        response = self.client.delete(reverse('deleteLesson', args=[self.lesson.lesson_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Lesson deleted successfully"})
        self.assertFalse(Lesson.objects.filter(lesson_ID=self.lesson.lesson_ID).exists())

    def test_delete_lesson_not_found(self):
        response = self.client.delete(reverse('deleteLesson', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Lesson not found"})


class ModuleViewsTestCase(TestCase):
    def setUp(self):
        self.module = Module.objects.create(
            module_ID=1,
            module_name="Test Module",
            module_description="Test Description"
        )
        self.lesson = Lesson.objects.create(
            lesson_ID=1,
            lesson_name="Test Lesson",
            lesson_content=None
        )

    def test_create_module_success(self):
        response = self.client.post(reverse('createModule'), {
            'name': 'New Module',
            'description': 'New Description'
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Module created successfully"})
        self.assertTrue(Module.objects.filter(module_name='New Module').exists())

    def test_create_module_missing_fields(self):
        response = self.client.post(reverse('createModule'), {
            'name': '',
            'description': 'New Description'
        })
        self.assertEqual(response.status_code, 400)
        self.assertJSONEqual(response.content, {"error": "Missing fields"})

    def test_get_all_modules(self):
        response = self.client.get(reverse('getModules'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_get_module_success(self):
        response = self.client.get(reverse('getModule', args=[self.module.module_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['module_name'], self.module.module_name)

    def test_get_module_not_found(self):
        response = self.client.get(reverse('getModule', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Module not found"})

    def test_update_module_success(self):
        response = self.client.put(reverse('updateModule', args=[self.module.module_ID]), {
            'name': 'Updated Module',
            'description': 'Updated Description'
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Module updated successfully"})
        self.module.refresh_from_db()
        self.assertEqual(self.module.module_name, 'Updated Module')

    def test_update_module_not_found(self):
        response = self.client.put(reverse('updateModule', args=[999]), {
            'name': 'Updated Module',
            'description': 'Updated Description'
        }, content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Module not found"})

    def test_delete_module_success(self):
        response = self.client.delete(reverse('deleteModule', args=[self.module.module_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Module deleted successfully"})
        self.assertFalse(Module.objects.filter(module_ID=self.module.module_ID).exists())

    def test_delete_module_not_found(self):
        response = self.client.delete(reverse('deleteModule', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Module not found"})

    def test_get_module_lessons_success(self):
        ModuleLesson.objects.create(module=self.module, lesson=self.lesson, order_number=1)
        response = self.client.get(reverse('getModuleLessons', args=[self.module.module_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_get_module_lessons_not_found(self):
        response = self.client.get(reverse('getModuleLessons', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Module not found"})


class QuizViewsTestCase(TestCase):
    def setUp(self):
        self.quiz = Quiz.objects.create(
            quiz_ID=1,
            quiz_name="Test Quiz",
            quiz_description="Test Description",
            quiz_questions=10,
            quiz_pass_mark=50
        )
        self.question = QuizQuestion.objects.create(
            question_ID=1,
            quiz=self.quiz,
            question_text="Test Question",
            answer_choices={"A": "Option A", "B": "Option B"},
            correct_answer="A"
        )

    def test_create_quiz_success(self):
        response = self.client.post(reverse('createQuiz'), {
            'name': 'New Quiz',
            'description': 'New Description',
            'questions': 5,
            'pass_mark': 60
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Quiz created successfully"})
        self.assertTrue(Quiz.objects.filter(quiz_name='New Quiz').exists())

    def test_create_quiz_missing_fields(self):
        response = self.client.post(reverse('createQuiz'), {
            'name': '',
            'description': 'New Description'
        })
        self.assertEqual(response.status_code, 400)
        self.assertJSONEqual(response.content, {"error": "Missing fields"})

    def test_get_all_quizzes(self):
        response = self.client.get(reverse('getQuizzes'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_get_quiz_success(self):
        response = self.client.get(reverse('getQuiz', args=[self.quiz.quiz_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['quiz_name'], self.quiz.quiz_name)

    def test_get_quiz_not_found(self):
        response = self.client.get(reverse('getQuiz', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Quiz not found"})

    def test_update_quiz_success(self):
        response = self.client.put(reverse('updateQuiz', args=[self.quiz.quiz_ID]), {
            'name': 'Updated Quiz',
            'description': 'Updated Description',
            'questions': 15,
            'pass_mark': 70
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Quiz updated successfully"})
        self.quiz.refresh_from_db()
        self.assertEqual(self.quiz.quiz_name, 'Updated Quiz')

    def test_update_quiz_not_found(self):
        response = self.client.put(reverse('updateQuiz', args=[999]), {
            'name': 'Updated Quiz',
            'description': 'Updated Description'
        }, content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Quiz not found"})

    def test_delete_quiz_success(self):
        response = self.client.delete(reverse('deleteQuiz', args=[self.quiz.quiz_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Quiz deleted successfully"})
        self.assertFalse(Quiz.objects.filter(quiz_ID=self.quiz.quiz_ID).exists())

    def test_delete_quiz_not_found(self):
        response = self.client.delete(reverse('deleteQuiz', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Quiz not found"})

    def test_get_quiz_questions_success(self):
        response = self.client.get(reverse('getQuizQuestions', args=[self.quiz.quiz_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_get_quiz_questions_not_found(self):
        response = self.client.get(reverse('getQuizQuestions', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Quiz not found"})


class QuestionViewsTestCase(TestCase):
    def setUp(self):
        self.quiz = Quiz.objects.create(
            quiz_ID=1,
            quiz_name="Test Quiz",
            quiz_description="Test Description",
            quiz_questions=10,
            quiz_pass_mark=50
        )
        self.question = QuizQuestion.objects.create(
            question_ID=1,
            quiz=self.quiz,
            question_text="Test Question",
            answer_choices={"A": "Option A", "B": "Option B"},
            correct_answer="A"
        )

    def test_create_question_success(self):
        response = self.client.post(reverse('createQuestion'), {
            'quiz_ID': self.quiz.quiz_ID,
            'question_text': 'New Question',
            'answer_options': '{"A": "Option A", "B": "Option B"}',
            'correct_answer': 'B'
        })
        self.assertEqual(response.status_code, 201)
        self.assertJSONEqual(response.content, {"message": "Question created successfully"})
        self.assertTrue(QuizQuestion.objects.filter(question_text='New Question').exists())

    def test_create_question_missing_fields(self):
        response = self.client.post(reverse('createQuestion'), {
            'quiz_ID': '',
            'question_text': '',
            'answer_options': '',
            'correct_answer': ''
        })
        self.assertEqual(response.status_code, 400)
        self.assertJSONEqual(response.content, {"error": "Missing fields"})

    def test_get_all_questions(self):
        response = self.client.get(reverse('getQuestions'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)

    def test_get_question_success(self):
        response = self.client.get(reverse('getQuestion', args=[self.question.question_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['question_text'], self.question.question_text)

    def test_get_question_not_found(self):
        response = self.client.get(reverse('getQuestion', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Question not found"})

    def test_update_question_success(self):
        response = self.client.put(reverse('updateQuestion', args=[self.question.question_ID]), {
            'quiz_ID': self.quiz.quiz_ID,
            'question_text': 'Updated Question',
            'answer_options': '{"A": "Option A", "B": "Option B"}',
            'correct_answer': 'A'
        }, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Question updated successfully"})
        self.question.refresh_from_db()
        self.assertEqual(self.question.question_text, 'Updated Question')

    def test_update_question_not_found(self):
        response = self.client.put(reverse('updateQuestion', args=[999]), {
            'quiz_ID': self.quiz.quiz_ID,
            'question_text': 'Updated Question',
            'answer_options': '{"A": "Option A", "B": "Option B"}',
            'correct_answer': 'A'
        }, content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Question not found"})

    def test_delete_question_success(self):
        response = self.client.delete(reverse('deleteQuestion', args=[self.question.question_ID]))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Question deleted successfully"})
        self.assertFalse(QuizQuestion.objects.filter(question_ID=self.question.question_ID).exists())

    def test_delete_question_not_found(self):
        response = self.client.delete(reverse('deleteQuestion', args=[999]))
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "Question not found"})