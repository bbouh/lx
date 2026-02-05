from django.utils import timezone
from django.db import transaction
from assessment.models import Quiz, QuizQuestion, QuizChoice
from progress.models import QuizAttempt, QuizAnswer
from core.constants import QuestionType, ProgressStatus


class QuizScoringService:

    @staticmethod
    def grade_mcq(question, submitted_choice_ids):
        correct_choice_ids = set(
            choice.id for choice in question.choices.filter(is_correct=True)
        )
        submitted_ids = set(int(x) for x in submitted_choice_ids if x)
        
        is_correct = correct_choice_ids == submitted_ids
        score = question.points if is_correct else 0
        
        return {
            'is_correct': is_correct,
            'score_awarded': score,
        }

    @staticmethod
    def grade_multi_select(question, submitted_choice_ids):
        correct_choice_ids = set(
            choice.id for choice in question.choices.filter(is_correct=True)
        )
        submitted_ids = set(int(x) for x in submitted_choice_ids if x)
        
        correct_count = len(correct_choice_ids & submitted_ids)
        incorrect_count = len(submitted_ids - correct_choice_ids)
        missed_count = len(correct_choice_ids - submitted_ids)
        
        partial_credit = max(0, (correct_count - incorrect_count - missed_count * 0.5) / len(correct_choice_ids))
        score = round(question.points * partial_credit, 2)
        
        is_correct = len(correct_choice_ids) == len(submitted_ids) and len(submitted_ids) == correct_count
        
        return {
            'is_correct': is_correct,
            'score_awarded': score,
        }

    @staticmethod
    def grade_true_false(question, submitted_choice_id):
        correct_choice = question.choices.filter(is_correct=True).first()
        is_correct = False
        
        if correct_choice and str(correct_choice.id) == submitted_choice_id:
            is_correct = True
        
        score = question.points if is_correct else 0
        
        return {
            'is_correct': is_correct,
            'score_awarded': score,
        }

    @staticmethod
    def grade_short_answer(question, submitted_text):
        correct_texts = list(
            choice.text.lower().strip()
            for choice in question.choices.filter(is_correct=True)
        )
        answer = submitted_text.strip().lower()
        
        is_correct = any(correct in answer or answer in correct for correct in correct_texts)
        score = question.points if is_correct else 0
        
        return {
            'is_correct': is_correct,
            'score_awarded': score,
        }

    @staticmethod
    @transaction.atomic
    def grade_and_save_attempt(quiz_attempt, answers_data):
        total_score = 0
        max_possible_score = 0
        
        for question_id, answer_data in answers_data.items():
            question = QuizQuestion.objects.get(id=question_id)
            max_possible_score += question.points
            
            if question.question_type == QuestionType.MCQ:
                result = QuizScoringService.grade_mcq(
                    question, answer_data.get('choices', [])
                )
            elif question.question_type == QuestionType.MULTI_SELECT:
                result = QuizScoringService.grade_multi_select(
                    question, answer_data.get('choices', [])
                )
            elif question.question_type == QuestionType.TRUE_FALSE:
                result = QuizScoringService.grade_true_false(
                    question, answer_data.get('choice', '')
                )
            elif question.question_type == QuestionType.SHORT_ANSWER:
                result = QuizScoringService.grade_short_answer(
                    question, answer_data.get('text', '')
                )
            else:
                result = {'is_correct': False, 'score_awarded': 0}
            
            total_score += result['score_awarded']
            
            quiz_answer = QuizAnswer.objects.create(
                quiz_attempt=quiz_attempt,
                question=question,
                text_answer=answer_data.get('text', ''),
                is_correct=result['is_correct'],
                score_awarded=result['score_awarded'],
            )
            
            if answer_data.get('choices'):
                choices = QuizChoice.objects.filter(id__in=answer_data['choices'])
                quiz_answer.selected_choices.set(choices)
        
        percentage = (total_score / max_possible_score * 100) if max_possible_score > 0 else 0
        passed = percentage >= quiz_attempt.quiz.passing_score
        
        quiz_attempt.total_score = total_score
        quiz_attempt.passed = passed
        quiz_attempt.submitted_at = timezone.now()
        quiz_attempt.save()
        
        return quiz_attempt

    @staticmethod
    def get_attempt_count(user, quiz):
        return QuizAttempt.objects.filter(
            user=user,
            quiz=quiz,
            submitted_at__isnull=False
        ).count()

    @staticmethod
    def can_attempt(user, quiz):
        return QuizScoringService.get_attempt_count(user, quiz) < quiz.attempts_allowed

    @staticmethod
    @transaction.atomic
    def start_attempt(user, quiz):
        if not QuizScoringService.can_attempt(user, quiz):
            return None
        
        attempt = QuizAttempt.objects.create(
            user=user,
            quiz=quiz,
            started_at=timezone.now(),
        )
        
        return attempt
