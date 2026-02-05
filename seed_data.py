"""
Seed data script for Linux Mastery Platform
Run with: python manage.py shell < seed_data.py
Or: python seed_data.py (Django settings configured automatically)
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'linux_mastery.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.utils import timezone
from curriculum.models import Course, Chapter, Lesson
from accounts.models import UserProfile
from progress.models import Enrollment
from core.constants import ContentStatus, ProgressStatus

User = get_user_model()


def run():
    print("Creating seed data...")

    # Create superuser
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'is_staff': True,
            'is_superuser': True,
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        print(f"  Created admin user: {admin_user.username}")
    else:
        print(f"  Admin user already exists: {admin_user.username}")

    # Create admin profile
    admin_profile, created = UserProfile.objects.get_or_create(
        user=admin_user,
        defaults={
            'display_name': 'Administrator',
            'role': 'admin',
        }
    )
    if created:
        print(f"  Created admin profile")
    else:
        print(f"  Admin profile already exists")

    # Create student user
    student_user, created = User.objects.get_or_create(
        username='student',
        defaults={
            'email': 'student@example.com',
            'is_staff': False,
            'is_superuser': False,
        }
    )
    if created:
        student_user.set_password('student123')
        student_user.save()
        print(f"  Created student user: {student_user.username}")
    else:
        print(f"  Student user already exists: {student_user.username}")

    # Create student profile
    student_profile, created = UserProfile.objects.get_or_create(
        user=student_user,
        defaults={
            'display_name': 'Test Student',
            'role': 'student',
        }
    )
    if created:
        print(f"  Created student profile")
    else:
        print(f"  Student profile already exists")

    # Create Course
    course, created = Course.objects.get_or_create(
        slug='linux-mastery',
        defaults={
            'title': 'Linux Mastery',
            'description': 'Master Linux from scratch - the complete journey from beginner to advanced user.',
            'level_range': 'Beginner to Advanced',
            'status': ContentStatus.PUBLISHED,
        }
    )
    if created:
        print(f"  Created course: {course.title}")
    else:
        print(f"  Course already exists: {course.title}")

    # Create Chapters
    chapters_data = [
        {'title': 'Introduction to Linux', 'slug': 'intro', 'order': 0},
        {'title': 'Command Line Basics', 'slug': 'cli-basics', 'order': 1},
        {'title': 'File System Mastery', 'slug': 'file-system', 'order': 2},
    ]

    chapters = []
    for ch_data in chapters_data:
        chapter, created = Chapter.objects.get_or_create(
            course=course,
            slug=ch_data['slug'],
            defaults={
                'title': ch_data['title'],
                'order_index': ch_data['order'],
                'summary': f'Learn about {ch_data["title"].lower()} in this comprehensive chapter.',
                'status': ContentStatus.PUBLISHED,
            }
        )
        chapters.append(chapter)
        if created:
            print(f"    Created chapter: {chapter.title}")
        else:
            print(f"    Chapter already exists: {chapter.title}")

    # Create Lessons for Chapter 1 (Introduction)
    lessons_ch1 = [
        {'title': 'What is Linux?', 'slug': 'what-is-linux', 'order': 0, 'content': 'Linux is a free, open-source operating system kernel...'},
        {'title': 'History of Linux', 'slug': 'history-linux', 'order': 1, 'content': 'Linux was created by Linus Torvalds in 1991...'},
        {'title': 'Linux Distributions', 'slug': 'distributions', 'order': 2, 'content': 'A Linux distribution is a package of Linux kernel and...'},
    ]

    chapter1 = chapters[0]
    for ls_data in lessons_ch1:
        lesson, created = Lesson.objects.get_or_create(
            chapter=chapter1,
            slug=ls_data['slug'],
            defaults={
                'title': ls_data['title'],
                'order_index': ls_data['order'],
                'content_body': ls_data['content'],
                'estimated_minutes': 10,
                'status': ContentStatus.PUBLISHED,
            }
        )
        if created:
            print(f"      Created lesson: {lesson.title}")
        else:
            print(f"      Lesson already exists: {lesson.title}")

    # Create Lessons for Chapter 2 (CLI Basics)
    lessons_ch2 = [
        {'title': 'Opening the Terminal', 'slug': 'open-terminal', 'order': 0, 'content': 'To open the terminal, press Ctrl+Alt+T...'},
        {'title': 'Basic Commands', 'slug': 'basic-commands', 'order': 1, 'content': 'cd, ls, pwd are your first commands...'},
        {'title': 'Navigation Commands', 'slug': 'navigation', 'order': 2, 'content': 'Learn to navigate directories with cd, ls, and more...'},
    ]

    chapter2 = chapters[1]
    for ls_data in lessons_ch2:
        lesson, created = Lesson.objects.get_or_create(
            chapter=chapter2,
            slug=ls_data['slug'],
            defaults={
                'title': ls_data['title'],
                'order_index': ls_data['order'],
                'content_body': ls_data['content'],
                'estimated_minutes': 15,
                'status': ContentStatus.PUBLISHED,
            }
        )
        if created:
            print(f"      Created lesson: {lesson.title}")
        else:
            print(f"      Lesson already exists: {lesson.title}")

    # Create Lessons for Chapter 3 (File System)
    lessons_ch3 = [
        {'title': 'Understanding Files and Directories', 'slug': 'files-dirs', 'order': 0, 'content': 'Everything in Linux is a file, including directories...'},
        {'title': 'File Permissions', 'slug': 'file-permissions', 'order': 1, 'content': 'Linux has three types of permissions: read, write, execute...'},
        {'title': 'Managing Files', 'slug': 'managing-files', 'order': 2, 'content': 'cp, mv, rm are essential file management commands...'},
    ]

    chapter3 = chapters[2]
    for ls_data in lessons_ch3:
        lesson, created = Lesson.objects.get_or_create(
            chapter=chapter3,
            slug=ls_data['slug'],
            defaults={
                'title': ls_data['title'],
                'order_index': ls_data['order'],
                'content_body': ls_data['content'],
                'estimated_minutes': 20,
                'status': ContentStatus.PUBLISHED,
            }
        )
        if created:
            print(f"      Created lesson: {lesson.title}")
        else:
            print(f"      Lesson already exists: {lesson.title}")

    # Create enrollment for student
    enrollment, created = Enrollment.objects.get_or_create(
        user=student_user,
        course=course,
        defaults={
            'status': ContentStatus.PUBLISHED,
        }
    )
    if created:
        print(f"  Created enrollment for student")
    else:
        print(f"  Enrollment already exists for student")

    print("\nSeed data completed successfully!")
    print(f"\nLogin credentials:")
    print(f"  Admin: admin / admin123")
    print(f"  Student: student / student123")


if __name__ == '__main__':
    run()
