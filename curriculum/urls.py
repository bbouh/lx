from django.urls import path
from curriculum import views

app_name = 'curriculum'

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('search/', views.search, name='search'),
    path('course/<slug:course_slug>/', views.course_detail, name='course_detail'),
    path('course/<slug:course_slug>/<slug:chapter_slug>/', views.chapter_detail, name='chapter_detail'),
    path('course/<slug:course_slug>/<slug:chapter_slug>/<slug:lesson_slug>/', views.lesson_detail, name='lesson_detail'),
]
