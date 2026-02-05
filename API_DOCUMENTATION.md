# Linux Mastery API Documentation

## Base URL
```
http://localhost:8000/api/v1/
```

## Authentication

### Obtain Token
```bash
POST /api/v1/token/
Content-Type: application/json

{
    "username": "student",
    "password": "student123"
}
```

Response:
```json
{
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### Refresh Token
```bash
POST /api/v1/token/refresh/
Content-Type: application/json

{
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

## Courses

### List All Courses
```bash
GET /api/v1/courses/
```

Response:
```json
{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "title": "Linux Mastery",
            "slug": "linux-mastery",
            "description": "Master Linux from scratch...",
            "level_range": "Beginner to Advanced",
            "chapters_count": 3,
            "lessons_count": 9
        }
    ]
}
```

### Course Detail
```bash
GET /api/v1/courses/{id}/
```

Response:
```json
{
    "id": 1,
    "title": "Linux Mastery",
    "slug": "linux-mastery",
    "description": "Master Linux from scratch...",
    "level_range": "Beginner to Advanced",
    "chapters": [
        {
            "id": 1,
            "title": "Introduction to Linux",
            "slug": "intro",
            "summary": "Learn about introduction to linux...",
            "order_index": 0,
            "lessons": [
                {
                    "id": 1,
                    "title": "What is Linux?",
                    "slug": "what-is-linux",
                    "estimated_minutes": 10,
                    "order_index": 0
                }
            ]
        }
    ]
}
```

### Course Chapters
```bash
GET /api/v1/courses/{id}/chapters/
```

### Course Progress (Authenticated)
```bash
GET /api/v1/courses/{id}/progress/
Authorization: Bearer {access_token}

Response:
{
    "enrolled": true,
    "id": 1,
    "course": {...},
    "enrolled_at": "2026-02-05T10:00:00Z",
    "progress_percent": 25,
    "completed_lessons": 2,
    "total_lessons": 9
}
```

---

## Chapters

### List Chapters
```bash
GET /api/v1/chapters/
```

### Chapter Lessons
```bash
GET /api/v1/chapters/{id}/lessons/
```

---

## Lessons

### List Lessons
```bash
GET /api/v1/lessons/
```

### Lesson Detail
```bash
GET /api/v1/lessons/{id}/
```

### Mark Lesson Complete (Authenticated)
```bash
POST /api/v1/lessons/{id}/complete/
Authorization: Bearer {access_token}

Response:
{
    "status": "completed",
    "lesson": {
        "id": 1,
        "title": "What is Linux?",
        "slug": "what-is-linux",
        ...
    }
}
```

---

## Exercises

### List Exercises
```bash
GET /api/v1/exercises/
```

### Exercise Detail
```bash
GET /api/v1/exercises/{id}/
```

---

## Quizzes

### List Quizzes
```bash
GET /api/v1/quizzes/
```

### Quiz Detail
```bash
GET /api/v1/quizzes/{id}/
```

---

## Progress (Authenticated)

### User Enrollments
```bash
GET /api/v1/progress/
Authorization: Bearer {access_token}

Response:
{
    "enrollments": [
        {
            "id": 1,
            "course": {...},
            "enrolled_at": "2026-02-05T10:00:00Z",
            "progress_percent": 25,
            "completed_lessons": 2,
            "total_lessons": 9
        }
    ],
    "total_courses": 1,
    "completed_courses": 0
}
```

### Progress Dashboard
```bash
GET /api/v1/progress/dashboard/
Authorization: Bearer {access_token}

Response:
{
    "total_courses": 1,
    "completed_courses": 0,
    "total_lessons": 9,
    "completed_lessons": 2,
    "overall_progress": 22,
    "enrollments": [...]
}
```

---

## Health Check

```bash
GET /api/v1/health/

Response:
{
    "status": "healthy",
    "service": "linux-mastery-api"
}
```

---

## Error Responses

### 401 Unauthorized
```json
{
    "detail": "Authentication credentials were not provided."
}
```

### 404 Not Found
```json
{
    "detail": "Not found."
}
```

### 429 Rate Limited
```json
{
    "error": "Rate limit exceeded. Please wait before submitting again."
}
```

---

## Rate Limits

| Endpoint | Limit |
|----------|-------|
| Submit Exercise | 10 requests/minute |
| Submit Quiz | 5 requests/5 minutes |
| Mark Complete | 30 requests/minute |

---

## HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 429 | Rate Limited |
| 500 | Server Error |
