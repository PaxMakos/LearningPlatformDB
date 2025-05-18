import json

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import Quiz, QuizQuestion


@require_http_methods(["POST"])
@csrf_exempt
def createQuiz(request):
    try:
        name = request.POST.get('name')
        description = request.POST.get('description')
        questions = int(request.POST.get('questions', 0))
        pass_mark = int(request.POST.get('pass_mark', 50))

        if not name or not description:
            return JsonResponse({"error": "Missing fields"}, status=400)

        Quiz.objects.create(
            quiz_name=name,
            quiz_description=description,
            quiz_questions=questions,
            quiz_pass_mark=pass_mark
        )

        return JsonResponse({"message": "Quiz created successfully"}, status=201)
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
def getAllQuizzes(request):
    try:
        quizzes = Quiz.objects.all()
        quiz_list = [
            {
                "quiz_ID": quiz.quiz_ID,
                "quiz_name": quiz.quiz_name,
                "quiz_description": quiz.quiz_description,
                "quiz_questions": quiz.quiz_questions,
                "quiz_pass_mark": quiz.quiz_pass_mark
            }
            for quiz in quizzes
        ]

        return JsonResponse(quiz_list, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getQuiz(request, quiz_id):
    try:
        quiz = Quiz.objects.get(quiz_ID=quiz_id)
        quiz_data = {
            "quiz_ID": quiz.quiz_ID,
            "quiz_name": quiz.quiz_name,
            "quiz_description": quiz.quiz_description,
            "quiz_questions": quiz.quiz_questions,
            "quiz_pass_mark": quiz.quiz_pass_mark
        }
        return JsonResponse(quiz_data, status=200)
    except Quiz.DoesNotExist:
        return JsonResponse({"error": "Quiz not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateQuiz(request, quiz_id):
    try:
        data = json.loads(request.body)
        name = data.get('name')
        description = data.get('description')
        questions = data.get('questions')
        pass_mark = data.get('pass_mark')

        quiz = Quiz.objects.get(quiz_ID=quiz_id)

        if name:
            quiz.quiz_name = name
        if description:
            quiz.quiz_description = description
        if questions:
            quiz.quiz_questions = questions
        if pass_mark:
            quiz.quiz_pass_mark = pass_mark

        quiz.save()

        return JsonResponse({"message": "Quiz updated successfully"}, status=200)
    except Quiz.DoesNotExist:
        return JsonResponse({"error": "Quiz not found"}, status=404)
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
def deleteQuiz(request):
    try:
        quiz_id = request.POST.get('quiz_ID')
        quiz = Quiz.objects.get(quiz_ID=quiz_id)
        quiz.delete()
        return JsonResponse({"message": "Quiz deleted successfully"}, status=200)
    except Quiz.DoesNotExist:
        return JsonResponse({"error": "Quiz not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getQuizQuestions(request, quiz_id):
    try:
        quiz = Quiz.objects.get(quiz_ID=quiz_id)
        questions = QuizQuestion.objects.filter(quiz=quiz)
        question_list = [
            {
                "question_ID": question.question_ID,
                "question_text": question.question_text,
                "answer_choices": question.answer_choices,
                "correct_answer": question.correct_answer
            }
            for question in questions
        ]
        return JsonResponse(question_list, safe=False, status=200)
    except Quiz.DoesNotExist:
        return JsonResponse({"error": "Quiz not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)