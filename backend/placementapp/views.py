from django.utils import timezone  
from .models import PlacementPost, PlacementApplication
from .serializers import PlacementPostSerializer, PlacementApplicationSerializer
from rest_framework import generics, permissions

# Existing view
class PlacementPostListCreateView(generics.ListCreateAPIView):
    queryset = PlacementPost.objects.all()
    serializer_class = PlacementPostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(posted_by=self.request.user)

class PlacementPostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PlacementPost.objects.all()
    serializer_class = PlacementPostSerializer
    permission_classes = [permissions.IsAuthenticated]

# New views for application
class PlacementApplicationListCreateView(generics.ListCreateAPIView):
    queryset = PlacementApplication.objects.all()
    serializer_class = PlacementApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(applied_at=timezone.now())
