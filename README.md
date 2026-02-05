# Linux Mastery Platform

A Django-based e-learning platform for mastering Linux from beginner to advanced level.

## Features

### Core Features
- **Course Management**: Hierarchical content (Courses → Chapters → Lessons)
- **Progress Tracking**: Track student progress through courses
- **Exercises**: Multiple choice, multi-select, true/false, and short answer exercises
- **Quizzes**: Timed quizzes with multiple attempts and scoring
- **Search**: Full-text search across lessons and chapters
- **Sidebar Navigation**: Interactive chapter outlines

### Editorial Workflow
- **Draft → In Review → Published → Archived**
- **Content Review Log**: Audit trail for all publishing actions
- **Permission Groups**: Author, Reviewer, Admin

### API
- **Django REST Framework** with JWT authentication
- **Full CRUD** for courses, chapters, lessons
- **Progress endpoints** for student tracking
- **Health check** endpoint

### Security
- **Rate Limiting**: Prevent abuse on submit endpoints
- **Security Headers**: X-Content-Type, X-Frame, X-SS-Protection
- **JWT Authentication**: Secure API access

## Quick Start

```bash
# Clone and setup
cd /home/bbouh/projects/lx
source venv/bin/activate
pip install -r requirements.txt

# Setup database
python manage.py migrate
python manage.py createsuperuser

# Create workflow groups
python manage.py shell -c "from core.services.permissions import create_workflow_groups; create_workflow_groups()"

# Run server
python manage.py runserver 0.0.0.0:8000
```

## URLs

| Page | URL |
|------|-----|
| Home | http://localhost:8000/ |
| Admin | http://localhost:8000/admin/ |
| Login | http://localhost:8000/accounts/login/ |
| Progress | http://localhost:8000/progress/dashboard/ |
| Search | http://localhost:8000/search/?q=query |

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/courses/` | GET | List courses |
| `/api/v1/courses/{id}/` | GET | Course detail |
| `/api/v1/progress/` | GET | User progress |
| `/api/v1/health/` | GET | Health check |

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for full API reference.

## Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Student | student | student123 |

## Tech Stack

- **Backend**: Django 6.0.2
- **Database**: PostgreSQL
- **API**: Django REST Framework 3.16
- **Auth**: Simple JWT
- **Frontend**: HTML/CSS/JavaScript (no framework)

## Project Structure

```
linux_mastery/
├── linux_mastery/     # Django project settings
├── core/              # Core utilities
│   ├── constants.py  # Enums and choices
│   ├── models/       # BaseModel, ContentReviewLog
│   └── services/     # Permissions, workflow
├── accounts/          # User management
├── curriculum/        # Course content
├── assessment/        # Exercises & Quizzes
├── progress/          # Progress tracking
├── api/               # REST API
├── templates/        # HTML templates
├── static/           # CSS & JS
│   ├── css/         # Modular stylesheets
│   └── js/          # Modular scripts
├── logs/             # Application logs
├── requirements.txt  # Python dependencies
└── README.md        # This file
```

## Commands

```bash
# Create groups
python manage.py shell -c "from core.services.permissions import create_workflow_groups; create_workflow_groups()"

# Check logs
tail -f logs/django.log

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Run tests
python manage.py test
```

## License

MIT License
# lx
