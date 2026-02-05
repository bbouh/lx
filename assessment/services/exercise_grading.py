import re
from django.utils import timezone
from django.db import transaction
from assessment.models import Exercise, ExerciseChoice, ExerciseEvaluationRule
from progress.models import ExerciseAttempt
from core.constants import ExerciseType, ProgressStatus


class ExerciseGradingService:
    
    @staticmethod
    def grade_mcq(exercise, submitted_answer):
        correct_choice_ids = set(
            choice.id for choice in exercise.choices.filter(is_correct=True)
        )
        submitted_ids = set(int(x) for x in submitted_answer.split(',') if x)
        
        is_correct = correct_choice_ids == submitted_ids
        
        if is_correct:
            score = exercise.max_score
            feedback = "Correct! Well done."
        else:
            score = 0
            correct_texts = ", ".join(
                c.text for c in exercise.choices.filter(is_correct=True)
            )
            feedback = f"Incorrect. The correct answer(s): {correct_texts}"
        
        return {
            'is_correct': is_correct,
            'score': score,
            'feedback': feedback,
        }
    
    @staticmethod
    def grade_multi_select(exercise, submitted_answer):
        correct_choice_ids = set(
            choice.id for choice in exercise.choices.filter(is_correct=True)
        )
        submitted_ids = set(int(x) for x in submitted_answer.split(',') if x)
        
        correct_count = len(correct_choice_ids & submitted_ids)
        incorrect_count = len(submitted_ids - correct_choice_ids)
        missed_count = len(correct_choice_ids - submitted_ids)
        
        partial_credit = max(0, (correct_count - incorrect_count - missed_count * 0.5) / len(correct_choice_ids))
        score = round(exercise.max_score * partial_credit, 2)
        
        is_correct = len(correct_choice_ids) == len(submitted_ids) and len(correct_choice_ids) == correct_count
        
        if is_correct:
            feedback = "Perfect! You selected all correct answers."
        elif score >= exercise.max_score * 0.7:
            feedback = f"Good job! You got most answers correct."
        elif score > 0:
            feedback = f"Partially correct. Score: {score}/{exercise.max_score}"
        else:
            feedback = "Incorrect. Review the material and try again."
        
        return {
            'is_correct': is_correct,
            'score': score,
            'feedback': feedback,
        }
    
    @staticmethod
    def grade_true_false(exercise, submitted_answer):
        correct_choice = exercise.choices.filter(is_correct=True).first()
        is_correct = False
        
        if correct_choice:
            correct_text = correct_choice.text.lower()
            answer = submitted_answer.strip().lower()
            is_correct = correct_text == answer or correct_text in answer
        
        if is_correct:
            score = exercise.max_score
            feedback = "Correct!"
        else:
            score = 0
            correct_text = correct_choice.text if correct_choice else "True"
            feedback = f"Incorrect. The correct answer is: {correct_text}"
        
        return {
            'is_correct': is_correct,
            'score': score,
            'feedback': feedback,
        }
    
    @staticmethod
    def grade_short_answer(exercise, submitted_answer, rules=None):
        if rules is None:
            rules = exercise.evaluation_rules.all()
        
        best_result = {'score': 0, 'is_correct': False, 'feedback': ''}
        
        for rule in rules:
            rule_result = ExerciseGradingService._apply_rule(
                rule, submitted_answer, exercise.max_score
            )
            
            if rule_result['score'] > best_result['score']:
                best_result = rule_result
        
        if not rules.exists():
            best_result = {
                'is_correct': False,
                'score': 0,
                'feedback': "This exercise doesn't have evaluation rules configured yet.",
            }
        
        return best_result
    
    @staticmethod
    def _apply_rule(rule, submitted_answer, max_score):
        answer = submitted_answer.strip().lower()
        rule_value = rule.rule_value.strip().lower()
        
        is_correct = False
        score = 0
        
        if rule.rule_type == 'exact_match':
            is_correct = answer == rule_value
            score = max_score if is_correct else 0
        
        elif rule.rule_type == 'contains_keywords':
            keywords = [k.strip().lower() for k in rule_value.split(',')]
            matched = sum(1 for kw in keywords if kw in answer)
            is_correct = matched == len(keywords)
            score = max_score if is_correct else round(max_score * matched / len(keywords), 2)
        
        elif rule.rule_type == 'regex_match':
            try:
                pattern = re.compile(rule_value, re.IGNORECASE)
                is_correct = bool(pattern.search(answer))
                score = max_score if is_correct else 0
            except re.error:
                is_correct = False
                score = 0
        
        if is_correct:
            feedback = "Correct!"
        else:
            feedback = rule.feedback_if_fail or "Incorrect. Please try again."
        
        return {
            'is_correct': is_correct,
            'score': score * rule.score_weight if rule.score_weight else score,
            'feedback': feedback,
        }
    
    @staticmethod
    @transaction.atomic
    def grade_and_save(exercise, user, submitted_answer):
        if exercise.exercise_type == ExerciseType.MCQ:
            result = ExerciseGradingService.grade_mcq(exercise, submitted_answer)
        elif exercise.exercise_type == ExerciseType.MULTI_SELECT:
            result = ExerciseGradingService.grade_multi_select(exercise, submitted_answer)
        elif exercise.exercise_type == ExerciseType.TRUE_FALSE:
            result = ExerciseGradingService.grade_true_false(exercise, submitted_answer)
        elif exercise.exercise_type == ExerciseType.SHORT_ANSWER:
            result = ExerciseGradingService.grade_short_answer(exercise, submitted_answer)
        else:
            result = {
                'is_correct': False,
                'score': 0,
                'feedback': "Unsupported exercise type",
            }
        
        attempt = ExerciseAttempt.objects.create(
            user=user,
            exercise=exercise,
            submitted_answer=submitted_answer,
            is_correct=result['is_correct'],
            score=result['score'],
            feedback=result['feedback'],
            graded_at=timezone.now(),
        )
        
        return attempt
