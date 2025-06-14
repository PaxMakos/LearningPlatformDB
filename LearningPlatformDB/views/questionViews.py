import json

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from LearningPlatformDB.models import QuizQuestion, Quiz


@require_http_methods(["POST"])
@csrf_exempt
def createQuestion(request):
    try:
        quiz_ID = request.POST.get('quiz_ID')
        question_text = request.POST.get('question_text')
        anwser_options_json = request.POST.get('answer_options')

        if anwser_options_json:
            answer_options = json.loads(anwser_options_json)
        else:
            answer_options = []

        correct_answer = request.POST.get('correct_answer')

        if not quiz_ID or not question_text or not answer_options or not correct_answer:
            return JsonResponse({"error": "Missing fields"}, status=400)

        QuizQuestion.objects.create(
            quiz = Quiz.objects.get(quiz_ID=quiz_ID),
            question_text = question_text,
            answer_choices = answer_options,
            correct_answer = correct_answer
        )

        return JsonResponse({"message": "Question created successfully"}, status=201)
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
def getAllQuestions(request):
    try:
        questions = QuizQuestion.objects.all()
        question_list = [
            {
                "question_ID": question.question_ID,
                "quiz_ID": question.quiz.quiz_ID,
                "question_text": question.question_text,
                "answer_choices": question.answer_choices,
                "correct_answer": question.correct_answer
            }
            for question in questions
        ]
        return JsonResponse(question_list, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["GET"])
@csrf_exempt
def getQuestion(request, question_id):
    try:
        question = QuizQuestion.objects.get(question_ID=question_id)
        question_data = {
            "question_ID": question.question_ID,
            "quiz_ID": question.quiz.quiz_ID,
            "question_text": question.question_text,
            "answer_choices": question.answer_choices,
            "correct_answer": question.correct_answer
        }
        return JsonResponse(question_data, status=200)
    except QuizQuestion.DoesNotExist:
        return JsonResponse({"error": "Question not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_http_methods(["PUT"])
@csrf_exempt
def updateQuestion(request, question_id):
    try:
        data = json.loads(request.body)

        quiz_ID = data.get('quiz_ID')
        question_text = data.get('question_text')
        answer_options = data.get('answer_options')
        correct_answer = data.get('correct_answer')

        question = QuizQuestion.objects.get(question_ID=question_id)

        if quiz_ID:
            question.quiz = Quiz.objects.get(quiz_ID=quiz_ID)
        if question_text:
            question.question_text = question_text
        if answer_options:
            question.answer_choices = answer_options
        if correct_answer:
            question.correct_answer = correct_answer

        question.save()

        return JsonResponse({"message": "Question updated successfully"}, status=200)
    except QuizQuestion.DoesNotExist:
        return JsonResponse({"error": "Question not found"}, status=404)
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
def deleteQuestion(request, question_id):
    try:
        question = QuizQuestion.objects.get(question_ID=question_id)
        question.delete()
        return JsonResponse({"message": "Question deleted successfully"}, status=200)
    except QuizQuestion.DoesNotExist:
        return JsonResponse({"error": "Question not found"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)