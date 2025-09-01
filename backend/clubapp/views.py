from rest_framework import generics, permissions
from rest_framework.authentication import TokenAuthentication
from .models import Announcement
from .serializers import AnnouncementSerializer

class AnnouncementListCreateView(generics.ListCreateAPIView):
    queryset = Announcement.objects.all().order_by('-posted_at')  

    serializer_class = AnnouncementSerializer
    permission_classes = [permissions.IsAuthenticated]
    authentication_classes = [TokenAuthentication]
   
    def perform_create(self, serializer):
       serializer.save(posted_by=self.request.user)
