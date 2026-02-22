from django.urls import path
from . import views

urlpatterns = [
    path('', views.CourseListView.as_view(), name='course_list'),
    path('course/<int:pk>/', views.CourseDetailView.as_view(), name='course_detail'),
    path('course/<int:pk>/enroll/', views.EnrollView.as_view(), name='enroll'),
    path('my-courses/', views.MyCoursesView.as_view(), name='my_courses'),
    path('lesson/<int:pk>/', views.LessonDetailView.as_view(), name='lesson_detail'),
]
