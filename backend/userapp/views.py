from rest_framework import generics, permissions
from .models import User, StudentProfile, FacultyProfile
from .serializers import UserSerializer, StudentProfileSerializer, FacultyProfileSerializer

# Register User
class UserRegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

# Get Profile (Student or Faculty based on role)
class StudentProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = StudentProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return StudentProfile.objects.get(user=self.request.user)

class FacultyProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = FacultyProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return FacultyProfile.objects.get(user=self.request.user)
