from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from curriculum.models import Course, Chapter, Lesson
from progress.models import Enrollment, LessonProgress
from core.constants import ContentStatus, ProgressStatus


@login_required
def enroll_course(request, course_id):
    """Enroll user in a course"""
    course = get_object_or_404(Course, id=course_id, status=ContentStatus.PUBLISHED)
    
    enrollment, created = Enrollment.objects.get_or_create(
        user=request.user,
        course=course,
        defaults={'status': ContentStatus.PUBLISHED}
    )
    
    if created:
        enrollment.enrolled_at = timezone.now()
        enrollment.save()
    
    return redirect('curriculum:course_detail', course_slug=course.slug)


@login_required
def progress_dashboard(request):
    """Show user's progress for all enrolled courses"""
    enrollments = Enrollment.objects.filter(
        user=request.user,
        status=ContentStatus.PUBLISHED
    ).select_related('course')
    
    progress_data = []
    for enrollment in enrollments:
        course = enrollment.course
        chapters = course.chapters.filter(status=ContentStatus.PUBLISHED).order_by('order_index')
        
        chapter_progress = []
        total_lessons = 0
        completed_lessons = 0
        next_lesson = None
        found_incomplete = False
        
        for chapter in chapters:
            lessons = chapter.lessons.filter(status=ContentStatus.PUBLISHED).order_by('order_index')
            lesson_progress_list = []
            
            for lesson in lessons:
                lp, created = LessonProgress.objects.get_or_create(
                    user=request.user,
                    lesson=lesson,
                    defaults={'status': ProgressStatus.NOT_STARTED}
                )
                lesson_progress_list.append({
                    'lesson': lesson,
                    'progress': lp,
                })
                total_lessons += 1
                if lp.status == ProgressStatus.COMPLETED:
                    completed_lessons += 1
                elif not found_incomplete:
                    next_lesson = lesson
                    found_incomplete = True
            
            chapter_progress.append({
                'chapter': chapter,
                'lessons': lesson_progress_list,
                'completed': sum(1 for lp in lesson_progress_list if lp['progress'].status == ProgressStatus.COMPLETED),
                'total': len(lesson_progress_list),
            })
        
        course_percent = int((completed_lessons / total_lessons * 100)) if total_lessons > 0 else 0
        
        progress_data.append({
            'enrollment': enrollment,
            'course': course,
            'chapters': chapter_progress,
            'total_lessons': total_lessons,
            'completed_lessons': completed_lessons,
            'course_percent': course_percent,
            'next_lesson': next_lesson,
        })
    
    return render(request, 'progress/dashboard.html', {
        'progress_data': progress_data,
    })


@login_required
def mark_complete(request, lesson_id):
    """Mark a lesson as complete"""
    lesson = get_object_or_404(Lesson, id=lesson_id, status=ContentStatus.PUBLISHED)
    
    progress, created = LessonProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson,
        defaults={'status': ProgressStatus.COMPLETED}
    )
    
    if not created and progress.status != ProgressStatus.COMPLETED:
        progress.status = ProgressStatus.COMPLETED
        progress.completed_at = timezone.now()
        progress.save()
    
    return redirect('curriculum:lesson_detail', 
                   course_slug=lesson.chapter.course.slug,
                   chapter_slug=lesson.chapter.slug,
                   lesson_slug=lesson.slug)


@login_required
def continue_learning(request):
    """Redirect to the last incomplete lesson across all courses"""
    incomplete = LessonProgress.objects.filter(
        user=request.user,
        status__in=[ProgressStatus.NOT_STARTED, ProgressStatus.IN_PROGRESS]
    ).select_related('lesson__chapter__course').order_by('-created_at')
    
    if incomplete.exists():
        last_progress = incomplete.first()
        lesson = last_progress.lesson
        return redirect('curriculum:lesson_detail',
                       course_slug=lesson.chapter.course.slug,
                       chapter_slug=lesson.chapter.slug,
                       lesson_slug=lesson.slug)
    
    return redirect('progress:progress_dashboard')
