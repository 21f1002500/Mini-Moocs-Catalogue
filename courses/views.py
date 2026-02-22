from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView, ListView, DetailView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Course, Lesson, Enrollment, LessonProgress

class SignupView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'

class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['is_enrolled'] = Enrollment.objects.filter(
                user=self.request.user, course=self.object
            ).exists()
        else:
            context['is_enrolled'] = False
        
        # Check progress for each lesson if enrolled
        if context['is_enrolled']:
            viewed_lessons = LessonProgress.objects.filter(
                user=self.request.user, lesson__course=self.object
            ).values_list('lesson_id', flat=True)
            context['viewed_lesson_ids'] = set(viewed_lessons)
        
        return context

class EnrollView(LoginRequiredMixin, CreateView):
    model = Enrollment
    fields = []
    
    def post(self, request, *args, **kwargs):
        course_id = self.kwargs.get('pk')
        course = Course.objects.get(pk=course_id)
        Enrollment.objects.get_or_create(user=request.user, course=course)
        return redirect('course_detail', pk=course_id)

class MyCoursesView(LoginRequiredMixin, ListView):
    model = Course
    template_name = 'courses/my_courses.html'
    context_object_name = 'courses'

    def get_queryset(self):
        return Course.objects.filter(enrollments__user=self.request.user)

class LessonDetailView(LoginRequiredMixin, DetailView):
    model = Lesson
    template_name = 'courses/lesson_detail.html'
    context_object_name = 'lesson'

    def get(self, request, *args, **kwargs):
        lesson = self.get_object()
        
        # Access control
        if not Enrollment.objects.filter(user=request.user, course=lesson.course).exists():
            return redirect('course_detail', pk=lesson.course.pk)
            
        # Track visit progress
        LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add next/prev lessons for better UX
        lessons = list(self.object.course.lessons.all())
        idx = lessons.index(self.object)
        context['prev_lesson'] = lessons[idx-1] if idx > 0 else None
        context['next_lesson'] = lessons[idx+1] if idx < len(lessons)-1 else None
        return context
