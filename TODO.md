# Linux Mastery Platform - TODO List

## Sprint 0 - Foundation (Completed ✅)

### Project Setup
- [x] Create Django project with 5 apps (core, accounts, curriculum, assessment, progress)
- [x] Configure settings.py with environment variables
- [x] Create core constants (ContentStatus, ProgressStatus, QuestionType, ExerciseType, etc.)
- [x] Create BaseModel with timestamps and status field
- [x] Split models into separate files per app (models/__init__.py)
- [x] Create services skeleton (assessment/services, progress/services)
- [x] Configure static/media files and logging
- [x] Generate and run migrations

### Django Admin Setup
- [x] Register Course, Chapter, Lesson in Admin
- [x] Add filters for status, search, ordering by order_index
- [x] Customize admin display (list_display, fieldsets)

### Seed Data (Idempotent)
- [x] Create superuser (admin / admin123)
- [x] Create Course: "Linux Mastery"
- [x] Create 3 Chapters with 9 Lessons
- [x] Create Student test user (student / student123)

### Data Summary
```
Courses: 1
Chapters: 3
Lessons: 9
Users: 2
Profiles: 2
Enrollments: 1
```

### Database Connected ✅
- PostgreSQL database: lx
- All migrations applied successfully

### Models Created

#### Core
- BaseModel (timestamps + status + archive/publish methods)

#### Accounts
- UserProfile (OneToOne with User, role, display_name, bio, preferred_language)

#### Curriculum
- Course (title, slug, description, level_range)
- Chapter (course FK, title, slug, order_index, summary)
- Lesson (chapter FK, title, slug, order_index, content_body, estimated_minutes, prerequisites M2M)
- LessonResource (lesson FK, resource_type, title, url, file, order_index)

#### Assessment
- Exercise (chapter FK, lesson FK optional, title, slug, prompt, exercise_type, difficulty, order_index, max_score)
- ExerciseChoice (exercise FK, text, is_correct, order_index)
- ExerciseEvaluationRule (exercise FK, rule_type, rule_value, feedback_if_fail, score_weight)
- Quiz (chapter FK, title, slug, order_index, time_limit_minutes, attempts_allowed, passing_score)
- QuizQuestion (quiz FK, question_text, question_type, points, order_index, explanation)
- QuizChoice (question FK, text, is_correct, order_index)

#### Progress
- Enrollment (user FK, course FK, enrolled_at) - unique(user, course)
- LessonProgress (user FK, lesson FK, status, completed_at, last_position) - unique(user, lesson)
- ExerciseAttempt (user FK, exercise FK, submitted_answer, is_correct, score, feedback, graded_at)
- QuizAttempt (user FK, quiz FK, started_at, submitted_at, total_score, passed)
- QuizAnswer (quiz_attempt FK, question FK, selected_choices M2M, text_answer, is_correct, score_awarded) - unique(quiz_attempt, question)

### Database Constraints (All Implemented)
- [x] Enrollment: unique(user, course)
- [x] LessonProgress: unique(user, lesson)
- [x] Chapter: unique(course, slug)
- [x] Lesson: unique(chapter, slug)
- [x] Exercise: unique(chapter, slug)
- [x] Quiz: unique(chapter, slug)
- [x] QuizAnswer: unique(quiz_attempt, question)

### Database Indexes (All Implemented)
- [x] Lesson: index(chapter, order_index)
- [x] Exercise: index(chapter, order_index)
- [x] Quiz: index(chapter, order_index)
- [x] ExerciseAttempt: index(user, created_at), index(exercise, created_at)
- [x] QuizAttempt: index(user, created_at), index(quiz, created_at)
- [x] Content status: index(status) on main content entities
- [x] LessonProgress: index(user, status)

### Deletion Policy (Implemented)
- [x] Use archived/status instead of hard delete for content with attempts

---

## Sprint 0 - Completed ✅

All tasks completed successfully!

### Definition of Done Status
- [x] ✅ التشغيل محليًا على PostgreSQL بدون أخطاء
- [x] ✅ دخول Admin وإضافة/تعديل المحتوى
- [x] ✅ migrations تعمل على قاعدة فارغة

### Ready for Sprint 1

---

## Sprint 1 - Content Browsing MVP (In Progress 🔄)

### Models
- [x] LessonResource (already created, optional for now)

### Pages & Views ✅
- [x] Course landing page (course list)
- [x] Chapter page (lesson list ordered by order_index)
- [x] Lesson page (content display)
- [x] Next/Prev navigation logic

### Content Visibility ✅
- [x] PublishedManager for filtering published content
- [x] All student-facing queries filtered by status

### URL Structure ✅
- [x] `/` - Course list
- [x] `/course/<slug>/` - Course detail
- [x] `/course/<course_slug>/<chapter_slug>/` - Chapter detail
- [x] `/course/<course_slug>/<chapter_slug>/<lesson_slug>/` - Lesson detail

### Templates Created ✅
- [x] `base.html` - Base template with navigation
- [x] `course_list.html` - Course listing
- [x] `course_detail.html` - Course with chapters
- [x] `chapter_detail.html` - Chapter with lessons
- [x] `lesson_detail.html` - Lesson content with Next/Prev

### Definition of Done
- [x] ✅ Navigation works (Course → Chapter → Lesson)
- [x] ✅ Next/Prev correct based on order_index
- [x] ✅ draft/in_review content hidden from students

---

## Sprint 1 - Completed Successfully! 🎉

### URL Structure Working
```
/                           - Course list
/course/linux-mastery/     - Course with 3 chapters
/course/linux-mastery/intro/what-is-linux/  - Lesson 1 (Next: History)
/course/linux-mastery/intro/history-linux/ - Lesson 2 (Prev: What, Next: Distros)
/course/linux-mastery/intro/linux-distributions/ - Lesson 3 (Prev: History)
```

### Features Implemented
- [x] Course listing with published filter
- [x] Chapter listing with lesson count
- [x] Lesson content display
- [x] Next/Prev navigation
- [x] Breadcrumbs
- [x] Responsive base template

---

## Sprint 2 - Progress MVP (Completed ✅)

### Features Implemented ✅
- [x] Enrollment logic (auto via "Start Course" button)
- [x] Mark lesson as complete (update status + completed_at)
- [x] Progress dashboard (chapter %, course %)
- [x] Continue Learning (last incomplete lesson)
- [x] LessonProgress created on first view (dashboard)

### URLs Working ✅
- `/progress/enroll/<course_id>/` - Enroll in course
- `/progress/dashboard/` - Progress dashboard
- `/progress/mark-complete/<lesson_id>/` - Mark lesson complete
- `/progress/continue-learning/` - Continue where left off

### Verified Working ✅
```
Student: student / student123
Enrollment: Linux Mastery (1 course)
Progress: 1/9 lessons completed (11%)
```

---

## Sprint 3 - Exercises MVP (Completed ✅)

### Exercise Grading Service ✅
- [x] MCQ grading (single correct answer)
- [x] Multi-select grading (partial credit)
- [x] True/False grading
- [x] Short Answer (exact_match, contains_keywords, regex)
- [x] Score calculation with weights
- [x] Feedback generation

### UI Views ✅
- [x] Exercise page (display, submit, feedback)
- [x] Attempt history page
- [x] Result page with score/feedback

### URLs Working ✅
- `/assessment/exercise/<course>/<chapter>/<slug>/` - Exercise detail
- `/assessment/exercise/<id>/submit/` - Submit answer
- `/assessment/exercise/<id>/history/` - Attempt history

### Verified Working ✅
```
MCQ Correct: {'is_correct': True, 'score': 10, 'feedback': 'Correct! Well done.'}
MCQ Wrong: {'is_correct': False, 'score': 0, 'feedback': 'Incorrect. The correct answer(s): ...'}
```

### Seed Data Created
- [x] Test exercise created: "What is Linux?" (MCQ, 2 choices)

---

## Refactoring - CSS to Static Files ✅

### Changes
- [x] Moved CSS from `<style>` in base.html to `static/css/main.css`
- [x] Added `{% load static %}` and `{% static 'css/main.css' %}` in base.html
- [x] Added `{% block head %}` and `{% block extra_js %}` for extensibility
- [x] Fixed login URL to use `{% url 'login' %}`
- [x] Added Django messages display
- [x] Dynamic year: `{% now "Y" %}`
- [x] Created `static/css/assessment.css` for quiz/assessment styles
- [x] Removed inline `<style>` from quiz_result.html and quiz_take.html
- [x] Added assessment.css via `{% block head %}` in quiz templates

### Benefits
- Better browser caching
- Easier maintenance (single source)
- Cleaner templates
- No code duplication
- Modular CSS (main.css for global, assessment.css for module-specific)

### Files Created
```
static/css/main.css       - Global styles
static/css/assessment.css - Quiz and assessment styles
```

### Settings Updated
- [x] Added STATIC_ROOT for production
- [x] Added STATICFILES_DIRS for development
- [x] Added collectstatic management command support

---

## Sprint 4 - Quizzes MVP (Completed ✅)

### Quiz Scoring Service ✅
- [x] MCQ grading (single correct answer)
- [x] True/False grading
- [x] Short Answer grading
- [x] Calculate total_score
- [x] Determine passed/failed based on passing_score
- [x] Handle attempts_allowed limit
- [x] Atomic submit (attempt + answers in one transaction)

### UI Views ✅
- [x] Quiz detail page (start quiz, show info)
- [x] Quiz start page (create attempt)
- [x] Quiz take page (answer questions with timer)
- [x] Quiz submit endpoint
- [x] Quiz result page with explanations
- [x] Quiz history page

### URLs Working ✅
- `/assessment/quiz/<course>/<chapter>/<slug>/` - Quiz detail
- `/assessment/quiz/<course>/<chapter>/<slug>/start/` - Start quiz
- `/assessment/quiz/<attempt_id>/submit/` - Submit quiz
- `/assessment/quiz/<attempt_id>/result/` - View result
- `/assessment/quiz/<course>/<chapter>/<slug>/history/` - History

### Templates Created ✅
- `assessment/quiz_detail.html` - Quiz info + start button
- `assessment/quiz_take.html` - Questions form + timer
- `assessment/quiz_result.html` - Score + question review
- `assessment/quiz_history.html` - All attempts table

### Verified Working ✅
```
Started attempt: 1
Completed attempt: passed=True, score=15
```

### Seed Data Created
- [x] Test quiz created: "Chapter Quiz" (2 questions)
- [ ] Create full quiz per chapter (10+ questions)

---

## Sprint 5 - UX & Search (Completed ✅)

### Search Feature ✅
- [x] Simple search (lessons + chapters)
- [x] Search form in header
- [x] Search results page with filtering
- [x] Search URL: `/search/?q=query`

### UI Enhancements ✅
- [x] Sidebar chapter outline with lesson navigation
- [x] Chapter detail page with sidebar
- [x] Responsive design (collapses on mobile)
- [x] Progress dashboard enhanced
- [x] Next lesson indicator
- [x] Chapter progress bars
- [x] Circular progress indicators

### Features Implemented
- [x] Search across lessons and chapters
- [x] Filter by content type (all/lessons/chapters)
- [x] Sidebar navigation in chapter pages
- [x] Continue Learning button points to next incomplete lesson
- [x] Progress percentage with visual indicators

---

## Sprint 6 - Editorial Workflow (Completed ✅)

### Workflow States
- [x] Draft → In Review → Published → Archived
- [x] Full workflow cycle with validation

### Permissions ✅
- [x] Django Groups: Author, Reviewer
- [x] Author: create/edit draft, submit for review
- [x] Reviewer: publish, archive, return for revision
- [x] Admin: full access

### ContentReviewLog (Audit Trail) ✅
- [x] Model: tracks all workflow actions
- [x] Fields: content_type, content_id, action, performed_by, notes
- [x] Helper method: log_action() for easy logging
- [x] Indexed for performance

### BaseModel Workflow Methods ✅
- [x] submit_for_review() - draft → in_review
- [x] publish() - in_review → published
- [x] archive() - any → archived
- [x] return_for_revision() - in_review → draft
- [x] reject() - in_review → draft with notes
- [x] unpublish() - published → draft
- [x] Status check methods: can_be_edited(), is_published(), etc.

### Admin Actions ✅
- [x] WorkflowActionsMixin for Course, Chapter, Lesson, Exercise, Quiz
- [x] Actions: Submit for Review, Publish, Archive, Return
- [x] Readonly fields based on status
- [x] Status badges in list display

### Services ✅
- [x] create_workflow_groups() - Creates Author/Reviewer groups
- [x] assign_user_to_group() - Assign users to groups
- [x] is_author(), is_reviewer(), is_admin() - Check permissions
- [x] can_edit_content(), can_publish_content() - Permission helpers

### Migrations Applied ✅
- [x] 0001_add_review_log.py

---

## Sprint 7 - Hardening (Completed ✅)

### Security ✅
- [x] Rate limiting on submit endpoints (10/min for exercises, 5/5min for quizzes)
- [x] Security headers middleware (X-Content-Type, X-Frame, X-XSS, CSP)
- [x] Cache-based rate limiting

### Performance ✅
- [x] Query optimization (select_related, prefetch_related)
- [x] Optimized curriculum views (course_list, course_detail, chapter_detail, lesson_detail)
- [x] Database indexes (already implemented)

### Monitoring ✅
- [x] Production logging configuration
- [x] Rotating log files (10MB, 5 backups)
- [x] Separate handlers for console and file
- [x] Error logging for django.request

### Configuration ✅
- [x] requirements.txt generated
- [x] Environment variables support (.env)
- [x] Static files configuration

### Middleware Added ✅
- [x] SecurityHeadersMiddleware
- [x] RateLimitMiddleware

---

## Release 4 - Production Ready ✅

### Core Features
- [x] Content browsing (Courses → Chapters → Lessons)
- [x] Progress tracking (Enrollment, LessonProgress)
- [x] Exercises (MCQ, Multi-select, True/False, Short Answer)
- [x] Quizzes (Timed, Multiple attempts, Scoring)
- [x] Search functionality
- [x] Sidebar navigation
- [x] Editorial workflow (Draft → Review → Published → Archived)

### Security
- [x] Django authentication
- [x] Permission groups (Author, Reviewer)
- [x] ContentReviewLog audit trail
- [x] Rate limiting
- [x] Security headers

### Performance
- [x] Query optimization
- [x] Database indexes
- [x] Caching support

### Ready for Production
- [x] requirements.txt
- [x] Environment configuration
- [x] Logging configuration
- [x] Static files handling

---

## Sprint 8 - Testing & API (In Progress 🔄)

### Django REST Framework ✅
- [x] Install Django REST Framework
- [x] Install djangorestframework-simplejwt
- [x] Add REST_FRAMEWORK settings

### API Serializers ✅
- [x] CourseSerializer, CourseListSerializer
- [x] ChapterSerializer, LessonSerializer
- [x] ExerciseSerializer, QuizSerializer
- [x] EnrollmentSerializer, LessonProgressSerializer

### API ViewSets ✅
- [x] CourseViewSet (list, detail, chapters, progress)
- [x] ChapterViewSet (list, detail, lessons)
- [x] LessonViewSet (list, detail, complete action)
- [x] ExerciseViewSet
- [x] QuizViewSet
- [x] ProgressViewSet (dashboard, list, retrieve)
- [x] HealthCheckView

### API Endpoints ✅
- [x] GET /api/v1/courses/ - List courses
- [x] GET /api/v1/courses/{id}/ - Course detail
- [x] GET /api/v1/courses/{id}/chapters/ - Course chapters
- [x] GET /api/v1/courses/{id}/progress/ - Course progress
- [x] GET /api/v1/chapters/ - List chapters
- [x] GET /api/v1/chapters/{id}/lessons/ - Chapter lessons
- [x] GET /api/v1/lessons/ - List lessons
- [x] POST /api/v1/lessons/{id}/complete/ - Mark lesson complete
- [x] GET /api/v1/progress/ - User progress
- [x] GET /api/v1/progress/dashboard/ - Progress dashboard
- [x] GET /api/v1/health/ - Health check

### URLs Working ✅
```
/api/v1/courses/           - Courses list
/api/v1/courses/1/         - Course detail with chapters
/api/v1/progress/          - User enrollments
/api/v1/health/            - Health check
```

### Verified Working ✅
```json
{
  "count": 1,
  "results": [{
    "id": 1,
    "title": "Linux Mastery",
    "chapters_count": 3,
    "lessons_count": 9
  }]
}
```

---

## Documentation ✅

### API Documentation
- [x] Full API reference in `API_DOCUMENTATION.md`
- [x] Authentication examples
- [x] Rate limiting documentation
- [x] Error response examples

### Project Documentation
- [x] README.md with setup instructions
- [x] Project structure overview
- [x] Quick start guide
- [x] Credentials reference

---

## Future Enhancements (Backlog)

### User Features
- [ ] User profile page
- [ ] Notifications system
- [ ] Course completion certificate
- [ ] Dark mode toggle

### Content Features
- [ ] Lesson prerequisites
- [ ] Rich text editor for content
- [ ] Image upload for lessons

### Gamification
- [ ] Achievements/badges
- [ ] Points system
- [ ] Leaderboard

---

---

## Static Files Organization (Modular CSS & JS) ✅

```
static/
├── css/
│   ├── main.css              # Global styles (base, layout, components)
│   ├── curriculum.css         # Course/Chapter/Lesson styles
│   ├── progress.css           # Progress dashboard styles
│   ├── assessment.css         # Exercise/Quiz styles
│   └── registration.css       # Login/Auth styles
└── js/
    ├── main.js               # Common utilities (LM namespace)
    ├── quiz/
    │   ├── quiz.js           # Quiz timer, answer tracking
    │   └── index.js          # Module exports
    ├── exercise/
    │   ├── exercise.js       # Exercise interactions
    │   └── index.js          # Module exports
    └── progress/
        ├── progress.js       # Progress animations, charts
        └── index.js          # Module exports
```

### Template Integration Pattern
```html
{% extends 'base.html' %}
{% load static %}

{% block title %}Page Title{% endblock %}

{% block head %}
<link rel="stylesheet" href="{% static 'css/module-name.css' %}">
{% endblock %}

{% block content %}
... content ...
{% endblock %}

{% block extra_js %}
<script src="{% static 'js/module/script.js' %}" defer></script>
{% endblock %}
```

### Benefits
- **Modularity**: Each module has its own CSS/JS
- **Maintainability**: Easy to find and edit styles
- **Performance**: Browser caching per module
- **Scalability**: Easy to add new modules

---

## File Structure

```
linux_mastery/
├── linux_mastery/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                   # Core utilities
│   ├── constants.py        # Enums and choices
│   └── models/
│       ├── __init__.py
│       └── base.py         # BaseModel
├── accounts/               # User management
│   └── models/
│       ├── __init__.py
│       └── user_profile.py
├── curriculum/             # Course content
│   └── models/
│       ├── __init__.py
│       ├── course.py
│       └── chapter.py
├── assessment/             # Exercises & Quizzes
│   ├── models/
│   │   ├── __init__.py
│   │   ├── exercise.py
│   │   └── quiz.py
│   └── services/          # Grading services
│       └── __init__.py
├── progress/               # Tracking & Progress
│   ├── models/
│   │   ├── __init__.py
│   │   └── tracking.py
│   └── services/
│       └── __init__.py
├── templates/              # HTML templates
│   ├── base.html
│   ├── registration/       # Auth templates
│   ├── curriculum/         # Course templates
│   ├── progress/          # Progress templates
│   └── assessment/         # Exercise/Quiz templates
├── media/                  # User uploads
├── static/                 # Static files (CSS, JS, images)
│   ├── css/               # Modular CSS files
│   └── js/                # Modular JS files
├── .env                    # Environment variables
├── manage.py
└── TODO.md                 # This file
```
├── manage.py
└── TODO.md                 # This file
```

---

## Running the Project

```bash
# Activate virtual environment
source venv/bin/activate

# Run development server
python manage.py runserver

# Create migrations (after model changes)
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

---

## Notes

- PostgreSQL can be enabled by changing DATABASES in settings.py
- All seed data scripts should be idempotent (safe to run multiple times)
- Use PublishedManager for all student-facing queries
- All models inherit from BaseModel (provides timestamps + status)
