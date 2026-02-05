from rest_framework import viewsets, views, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from curriculum.models import Course, Chapter, Lesson
from assessment.models import Exercise, Quiz
from progress.models import Enrollment, LessonProgress
from core.constants import ContentStatus, ProgressStatus
from .serializers import (
    CourseSerializer, CourseListSerializer,
    ChapterSerializer, LessonSerializer,
    ExerciseSerializer, QuizSerializer,
    EnrollmentSerializer, LessonProgressSerializer,
)


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Course.objects.filter(status=ContentStatus.PUBLISHED)
    permission_classes = [AllowAny]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return CourseListSerializer
        return CourseSerializer
    
    @action(detail=True, methods=['get'])
    def chapters(self, request, pk=None):
        """Get all chapters for a course"""
        course = self.get_object()
        chapters = course.chapters.filter(status=ContentStatus.PUBLISHED).order_by('order_index')
        serializer = ChapterSerializer(chapters, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def progress(self, request, pk=None):
        """Get user's progress for a course"""
        if not request.user.is_authenticated:
            return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
        
        course = self.get_object()
        enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
        
        if not enrollment:
            return Response({
                'enrolled': False,
                'progress_percent': 0,
            })
        
        serializer = EnrollmentSerializer(enrollment)
        return Response({
            'enrolled': True,
            **serializer.data,
        })


class ChapterViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Chapter.objects.filter(status=ContentStatus.PUBLISHED)
    serializer_class = ChapterSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        course_slug = self.kwargs.get('course_slug')
        if course_slug:
            return Chapter.objects.filter(
                course__slug=course_slug,
                status=ContentStatus.PUBLISHED
            ).order_by('order_index')
        return Chapter.objects.filter(status=ContentStatus.PUBLISHED)
    
    @action(detail=True, methods=['get'])
    def lessons(self, request, pk=None):
        """Get all lessons for a chapter"""
        chapter = self.get_object()
        lessons = chapter.lessons.filter(status=ContentStatus.PUBLISHED).order_by('order_index')
        serializer = LessonSerializer(lessons, many=True)
        return Response(serializer.data)


class LessonViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Lesson.objects.filter(status=ContentStatus.PUBLISHED)
    serializer_class = LessonSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        queryset = Lesson.objects.filter(status=ContentStatus.PUBLISHED)
        
        if self.action == 'list':
            chapter_slug = self.kwargs.get('chapter_slug')
            course_slug = self.kwargs.get('course_slug')
            if chapter_slug:
                queryset = queryset.filter(chapter__slug=chapter_slug)
            if course_slug:
                queryset = queryset.filter(chapter__course__slug=course_slug)
        
        return queryset.order_by('order_index')
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def complete(self, request, pk=None):
        """Mark a lesson as complete"""
        lesson = self.get_object()
        
        progress, created = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'status': ProgressStatus.COMPLETED}
        )
        
        if not created and progress.status != ProgressStatus.COMPLETED:
            progress.status = ProgressStatus.COMPLETED
            progress.save()
        
        return Response({
            'status': 'completed',
            'lesson': LessonSerializer(lesson).data,
        })


class ExerciseViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Exercise.objects.filter(status=ContentStatus.PUBLISHED)
    serializer_class = ExerciseSerializer
    permission_classes = [AllowAny]


class QuizViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Quiz.objects.filter(status=ContentStatus.PUBLISHED)
    serializer_class = QuizSerializer
    permission_classes = [AllowAny]
    
    @action(detail=True, methods=['get'])
    def questions(self, request, pk=None):
        """Get all questions for a quiz"""
        quiz = self.get_object()
        questions = quiz.questions.all().order_by('order_index')
        serializer = QuizSerializer(quiz)
        return Response(serializer.data)


class ProgressViewSet(viewsets.ViewSet, views.APIView):
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        """Get user's enrollments and progress"""
        enrollments = Enrollment.objects.filter(
            user=request.user,
            status=ContentStatus.PUBLISHED
        ).select_related('course')
        
        data = []
        for enrollment in enrollments:
            serializer = EnrollmentSerializer(enrollment)
            data.append(serializer.data)
        
        return Response({
            'enrollments': data,
            'total_courses': len(data),
            'completed_courses': sum(1 for e in data if e['progress_percent'] == 100),
        })
    
    def retrieve(self, request, pk=None):
        """Get specific enrollment progress"""
        enrollment = get_object_or_404(
            Enrollment,
            id=pk,
            user=request.user
        )
        serializer = EnrollmentSerializer(enrollment)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        """Get progress dashboard data"""
        enrollments = Enrollment.objects.filter(
            user=request.user,
            status=ContentStatus.PUBLISHED
        ).select_related('course')
        
        total_courses = enrollments.count()
        completed_courses = 0
        total_lessons = 0
        completed_lessons = 0
        
        enrollment_data = []
        for enrollment in enrollments:
            serializer = EnrollmentSerializer(enrollment)
            data = serializer.data
            enrollment_data.append(data)
            
            if data['progress_percent'] == 100:
                completed_courses += 1
            total_lessons += data['total_lessons']
            completed_lessons += data['completed_lessons']
        
        return Response({
            'total_courses': total_courses,
            'completed_courses': completed_courses,
            'total_lessons': total_lessons,
            'completed_lessons': completed_lessons,
            'overall_progress': int((completed_lessons / total_lessons * 100)) if total_lessons > 0 else 0,
            'enrollments': enrollment_data,
        })


class HealthCheckView(views.APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        return Response({
            'status': 'healthy',
            'service': 'linux-mastery-api',
        })
