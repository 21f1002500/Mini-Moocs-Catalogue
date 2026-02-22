from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from courses.views import SignupView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('courses.urls')),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', SignupView.as_view(), name='signup'),
]
