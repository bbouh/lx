from django.shortcuts import render, get_object_or_404
from django.db.models import Prefetch, Q
from curriculum.models import Course, Chapter, Lesson
from core.constants import ContentStatus


def get_published_course(course_slug):
    """Get published course or 404"""
    return get_object_or_404(
        Course.objects.filter(status=ContentStatus.PUBLISHED),
        slug=course_slug
    )


def get_published_chapter(course, chapter_slug):
    """Get published chapter or 404"""
    return get_object_or_404(
        Chapter.objects.filter(course=course, status=ContentStatus.PUBLISHED),
        slug=chapter_slug
    )


def get_published_lesson(chapter, lesson_slug):
    """Get published lesson or 404"""
    return get_object_or_404(
        Lesson.objects.filter(chapter=chapter, status=ContentStatus.PUBLISHED),
        slug=lesson_slug
    )


def course_list(request):
    """List all published courses"""
    courses = Course.objects.filter(
        status=ContentStatus.PUBLISHED
    ).prefetch_related(
        Prefetch('chapters', queryset=Chapter.objects.filter(status=ContentStatus.PUBLISHED))
    ).order_by('-created_at')
    
    return render(request, 'curriculum/course_list.html', {'courses': courses})


def search(request):
    """Search lessons and exercises"""
    query = request.GET.get('q', '').strip()
    content_type = request.GET.get('type', 'all')
    
    lessons = []
    exercises = []
    chapters = []
    
    if query:
        if content_type in ['all', 'lessons']:
            lessons = list(Lesson.objects.filter(
                Q(title__icontains=query) | Q(content_body__icontains=query),
                status=ContentStatus.PUBLISHED
            ).select_related('chapter', 'chapter__course')[:20])
        
        if content_type in ['all', 'chapters']:
            chapters = list(Chapter.objects.filter(
                Q(title__icontains=query) | Q(summary__icontains=query),
                status=ContentStatus.PUBLISHED
            ).select_related('course')[:20])
    
    return render(request, 'curriculum/search.html', {
        'query': query,
        'content_type': content_type,
        'lessons': lessons,
        'chapters': chapters,
    })


def course_detail(request, course_slug):
    """Show course details with chapters"""
    course = get_published_course(course_slug)
    chapters = list(course.chapters.filter(
        status=ContentStatus.PUBLISHED
    ).prefetch_related(
        Prefetch('lessons', queryset=Lesson.objects.filter(status=ContentStatus.PUBLISHED).order_by('order_index'))
    ).order_by('order_index'))
    
    return render(request, 'curriculum/course_detail.html', {
        'course': course,
        'chapters': chapters,
    })


def chapter_detail(request, course_slug, chapter_slug):
    """Show chapter details with lessons"""
    course = get_published_course(course_slug)
    chapter = get_published_chapter(course, chapter_slug)
    chapters = list(course.chapters.filter(
        status=ContentStatus.PUBLISHED
    ).prefetch_related(
        Prefetch('lessons', queryset=Lesson.objects.filter(status=ContentStatus.PUBLISHED).order_by('order_index'))
    ).order_by('order_index'))
    lessons = list(chapter.lessons.filter(status=ContentStatus.PUBLISHED).order_by('order_index'))
    
    return render(request, 'curriculum/chapter_detail.html', {
        'course': course,
        'chapter': chapter,
        'chapters': chapters,
        'lessons': lessons,
    })


def lesson_detail(request, course_slug, chapter_slug, lesson_slug):
    """Show lesson content with Next/Prev navigation"""
    course = get_published_course(course_slug)
    chapter = get_published_chapter(course, chapter_slug)
    lesson = get_published_lesson(chapter, lesson_slug)
    lessons = list(
        chapter.lessons.filter(status=ContentStatus.PUBLISHED)
        .order_by('order_index')
    )
    current_index = lessons.index(lesson)
    prev_lesson = lessons[current_index - 1] if current_index > 0 else None
    next_lesson = lessons[current_index + 1] if current_index < len(lessons) - 1 else None
    
    return render(request, 'curriculum/lesson_detail.html', {
        'course': course,
        'chapter': chapter,
        'lesson': lesson,
        'prev_lesson': prev_lesson,
        'next_lesson': next_lesson,
    })
