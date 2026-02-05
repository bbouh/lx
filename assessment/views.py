from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from assessment.models import Exercise, ExerciseChoice, ExerciseEvaluationRule, Quiz, QuizQuestion, QuizChoice
from assessment.services import ExerciseGradingService, QuizScoringService
from curriculum.models import Course
from core.constants import ContentStatus, ExerciseType, QuestionType
from progress.models import ExerciseAttempt, QuizAttempt, QuizAnswer


@login_required
def exercise_detail(request, course_id, chapter_slug, exercise_slug):
    course = get_object_or_404(Course, id=course_id, status=ContentStatus.PUBLISHED)
    exercise = get_object_or_404(
        Exercise,
        chapter__course=course,
        chapter__slug=chapter_slug,
        slug=exercise_slug,
        status=ContentStatus.PUBLISHED
    )
    
    choices = exercise.choices.all().order_by('order_index')
    last_attempt = ExerciseAttempt.objects.filter(
        user=request.user,
        exercise=exercise
    ).order_by('-created_at').first()
    
    context = {
        'course': course,
        'exercise': exercise,
        'choices': choices,
        'last_attempt': last_attempt,
        'exercise_type': exercise.exercise_type,
    }
    
    return render(request, 'assessment/exercise_detail.html', context)


@login_required
@require_POST
def submit_exercise(request, exercise_id):
    exercise = get_object_or_404(
        Exercise,
        id=exercise_id,
        status=ContentStatus.PUBLISHED
    )
    
    if exercise.exercise_type in [ExerciseType.MCQ, ExerciseType.MULTI_SELECT, ExerciseType.TRUE_FALSE]:
        submitted_answer = request.POST.get('answer', '')
    else:
        submitted_answer = request.POST.get('answer', '').strip()
    
    if not submitted_answer:
        return redirect('assessment:exercise_detail',
                       course_id=exercise.chapter.course.id,
                       chapter_slug=exercise.chapter.slug,
                       exercise_slug=exercise.slug)
    
    attempt = ExerciseGradingService.grade_and_save(
        exercise=exercise,
        user=request.user,
        submitted_answer=submitted_answer
    )
    
    return render(request, 'assessment/exercise_result.html', {
        'attempt': attempt,
        'exercise': exercise,
    })


@login_required
def exercise_history(request, exercise_id):
    exercise = get_object_or_404(
        Exercise,
        id=exercise_id,
        status=ContentStatus.PUBLISHED
    )
    
    attempts = ExerciseAttempt.objects.filter(
        user=request.user,
        exercise=exercise
    ).order_by('-created_at')
    
    return render(request, 'assessment/exercise_history.html', {
        'exercise': exercise,
        'attempts': attempts,
    })


@login_required
def quiz_detail(request, course_id, chapter_slug, quiz_slug):
    course = get_object_or_404(Course, id=course_id, status=ContentStatus.PUBLISHED)
    quiz = get_object_or_404(
        Quiz,
        chapter__course=course,
        chapter__slug=chapter_slug,
        slug=quiz_slug,
        status=ContentStatus.PUBLISHED
    )
    
    attempt_count = QuizScoringService.get_attempt_count(request.user, quiz)
    can_attempt = QuizScoringService.can_attempt(request.user, quiz)
    
    last_attempt = QuizAttempt.objects.filter(
        user=request.user,
        quiz=quiz,
        submitted_at__isnull=False
    ).order_by('-created_at').first()
    
    context = {
        'course': course,
        'quiz': quiz,
        'attempt_count': attempt_count,
        'can_attempt': can_attempt,
        'last_attempt': last_attempt,
    }
    
    return render(request, 'assessment/quiz_detail.html', context)


@login_required
def quiz_start(request, course_id, chapter_slug, quiz_slug):
    course = get_object_or_404(Course, id=course_id, status=ContentStatus.PUBLISHED)
    quiz = get_object_or_404(
        Quiz,
        chapter__course=course,
        chapter__slug=chapter_slug,
        slug=quiz_slug,
        status=ContentStatus.PUBLISHED
    )
    
    if not QuizScoringService.can_attempt(request.user, quiz):
        return redirect('assessment:quiz_detail',
                       course_id=course.id,
                       chapter_slug=chapter_slug,
                       quiz_slug=quiz_slug)
    
    attempt = QuizScoringService.start_attempt(request.user, quiz)
    
    if not attempt:
        return redirect('assessment:quiz_detail',
                       course_id=course.id,
                       chapter_slug=chapter_slug,
                       quiz_slug=quiz_slug)
    
    questions = quiz.questions.all().order_by('order_index')
    
    context = {
        'course': course,
        'quiz': quiz,
        'attempt': attempt,
        'questions': questions,
    }
    
    return render(request, 'assessment/quiz_take.html', context)


@login_required
@require_POST
def quiz_submit(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt,
        id=attempt_id,
        user=request.user,
        submitted_at__isnull=True
    )
    
    quiz = attempt.quiz
    course = quiz.chapter.course
    
    answers_data = {}
    
    for question in quiz.questions.all():
        question_id = str(question.id)
        
        if question.question_type in [QuestionType.MCQ, QuestionType.MULTI_SELECT]:
            selected = request.POST.getlist(f'question_{question_id}')
            answers_data[question.id] = {'choices': selected}
        else:
            text_answer = request.POST.get(f'question_{question_id}', '')
            answers_data[question.id] = {'text': text_answer}
    
    completed_attempt = QuizScoringService.grade_and_save_attempt(attempt, answers_data)
    
    return redirect('assessment:quiz_result', attempt_id=attempt.id)


@login_required
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt,
        id=attempt_id,
        user=request.user,
        submitted_at__isnull=False
    )
    
    quiz = attempt.quiz
    course = quiz.chapter.course
    
    answers = attempt.answers.all().order_by('question__order_index')
    
    max_score = sum(q.points for q in quiz.questions.all())
    percentage = (attempt.total_score / max_score * 100) if max_score > 0 else 0
    
    context = {
        'course': course,
        'quiz': quiz,
        'attempt': attempt,
        'answers': answers,
        'max_score': max_score,
        'percentage': round(percentage, 2),
    }
    
    return render(request, 'assessment/quiz_result.html', context)


@login_required
def quiz_history(request, course_id, chapter_slug, quiz_slug):
    course = get_object_or_404(Course, id=course_id, status=ContentStatus.PUBLISHED)
    quiz = get_object_or_404(
        Quiz,
        chapter__course=course,
        chapter__slug=chapter_slug,
        slug=quiz_slug,
        status=ContentStatus.PUBLISHED
    )
    
    attempts = QuizAttempt.objects.filter(
        user=request.user,
        quiz=quiz,
        submitted_at__isnull=False
    ).order_by('-created_at')
    
    context = {
        'course': course,
        'quiz': quiz,
        'attempts': attempts,
    }
    
    return render(request, 'assessment/quiz_history.html', context)
