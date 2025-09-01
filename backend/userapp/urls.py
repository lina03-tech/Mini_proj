from django.urls import path
from .views import UserRegisterView, StudentProfileView, FacultyProfileView

urlpatterns = [
    path('register/', UserRegisterView.as_view(), name='register'),
    path('student-profile/', StudentProfileView.as_view(), name='student-profile'),
    path('faculty-profile/', FacultyProfileView.as_view(), name='faculty-profile'),
]
