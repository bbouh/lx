from rest_framework import serializers
from curriculum.models import Course, Chapter, Lesson
from assessment.models import Exercise, Quiz, QuizQuestion
from progress.models import Enrollment, LessonProgress
from core.constants import ContentStatus, ProgressStatus


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'title', 'slug', 'content_body', 'estimated_minutes', 'order_index']


class ChapterSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)
    
    class Meta:
        model = Chapter
        fields = ['id', 'title', 'slug', 'summary', 'order_index', 'lessons']


class CourseSerializer(serializers.ModelSerializer):
    chapters = ChapterSerializer(many=True, read_only=True)
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'slug', 'description', 'level_range', 'chapters']


class CourseListSerializer(serializers.ModelSerializer):
    lessons_count = serializers.SerializerMethodField()
    chapters_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'slug', 'description', 'level_range', 'chapters_count', 'lessons_count']
    
    def get_lessons_count(self, obj):
        from django.db.models import Count
        from curriculum.models import Lesson
        return Lesson.objects.filter(
            chapter__course=obj,
            status=ContentStatus.PUBLISHED
        ).count()
    
    def get_chapters_count(self, obj):
        return obj.chapters.filter(status=ContentStatus.PUBLISHED).count()


class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = ['id', 'title', 'prompt', 'exercise_type', 'difficulty', 'max_score']


class QuizQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuizQuestion
        fields = ['id', 'question_text', 'question_type', 'points', 'order_index']


class QuizSerializer(serializers.ModelSerializer):
    questions = QuizQuestionSerializer(many=True, read_only=True)
    
    class Meta:
        model = Quiz
        fields = ['id', 'title', 'slug', 'time_limit_minutes', 'attempts_allowed', 'passing_score', 'questions']


class LessonProgressSerializer(serializers.ModelSerializer):
    lesson_title = serializers.CharField(source='lesson.title', read_only=True)
    
    class Meta:
        model = LessonProgress
        fields = ['id', 'lesson', 'lesson_title', 'status', 'completed_at']


class EnrollmentSerializer(serializers.ModelSerializer):
    course = CourseListSerializer(read_only=True)
    progress_percent = serializers.SerializerMethodField()
    completed_lessons = serializers.SerializerMethodField()
    total_lessons = serializers.SerializerMethodField()
    
    class Meta:
        model = Enrollment
        fields = ['id', 'course', 'enrolled_at', 'progress_percent', 'completed_lessons', 'total_lessons']
    
    def get_progress_percent(self, obj):
        from django.db.models import Count
        total = obj.course.lessons.filter(status=ContentStatus.PUBLISHED).count()
        if total == 0:
            return 0
        completed = LessonProgress.objects.filter(
            user=obj.user,
            lesson__in=obj.course.lessons.all(),
            status=ProgressStatus.COMPLETED
        ).count()
        return int((completed / total) * 100)
    
    def get_completed_lessons(self, obj):
        return LessonProgress.objects.filter(
            user=obj.user,
            lesson__in=obj.course.lessons.all(),
            status=ProgressStatus.COMPLETED
        ).count()
    
    def get_total_lessons(self, obj):
        return obj.course.lessons.filter(status=ContentStatus.PUBLISHED).count()
