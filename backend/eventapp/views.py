from rest_framework import generics, permissions
from .models import Event, EventComment
from .serializers import EventSerializer, EventCommentSerializer

# List & Create Events
class EventListCreateView(generics.ListCreateAPIView):
    queryset = Event.objects.all().order_by('-date')
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

# Retrieve / Update / Delete Events
class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# Create & List Comments for an Event
class EventCommentListCreateView(generics.ListCreateAPIView):
    serializer_class = EventCommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        event_id = self.kwargs['event_id']
        return EventComment.objects.filter(event__id=event_id)

    def perform_create(self, serializer):
        event_id = self.kwargs['event_id']
        serializer.save(user=self.request.user, event=Event.objects.get(id=event_id))
