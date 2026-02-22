from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Course, Lesson, Enrollment, LessonProgress

class MOOCTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.course = Course.objects.create(
            title='Test Course',
            short_description='Short desc',
            long_description='Long description'
        )
        self.lesson = Lesson.objects.create(
            course=self.course,
            title='Test Lesson',
            content='Lesson content',
            order=1
        )
        self.client = Client()

    def test_course_list_view(self):
        response = self.client.get(reverse('course_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Course')

    def test_enrollment_logic(self):
        self.client.login(username='testuser', password='password123')
        # Check enrollment page
        response = self.client.get(reverse('course_detail', args=[self.course.id]))
        self.assertContains(response, 'Enroll Now')

        # Perform enrollment
        response = self.client.post(reverse('enroll', args=[self.course.id]))
        self.assertEqual(response.status_code, 302) # Redirect to detail
        
        # Check if enrolled
        self.assertTrue(Enrollment.objects.filter(user=self.user, course=self.course).exists())
        
        # Check detail page status
        response = self.client.get(reverse('course_detail', args=[self.course.id]))
        self.assertContains(response, 'You are enrolled')

    def test_lesson_access_control(self):
        # Unauthenticated access
        response = self.client.get(reverse('lesson_detail', args=[self.lesson.id]))
        self.assertEqual(response.status_code, 302) # Redirect to login

        # Authenticated but not enrolled
        self.client.login(username='testuser', password='password123')
        response = self.client.get(reverse('lesson_detail', args=[self.lesson.id]))
        self.assertEqual(response.status_code, 302) # Redirect home or back to course

        # Enrolled access
        Enrollment.objects.create(user=self.user, course=self.course)
        response = self.client.get(reverse('lesson_detail', args=[self.lesson.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Lesson content')

    def test_lesson_progress_tracking(self):
        self.client.login(username='testuser', password='password123')
        Enrollment.objects.create(user=self.user, course=self.course)
        
        # Visit lesson
        self.client.get(reverse('lesson_detail', args=[self.lesson.id]))
        
        # Check progress
        self.assertTrue(LessonProgress.objects.filter(user=self.user, lesson=self.lesson).exists())
