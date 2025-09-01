from django.urls import path
from .views import EventListCreateView, EventDetailView, EventCommentListCreateView

urlpatterns = [
    path('', EventListCreateView.as_view(), name='event-list-create'),
    path('<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path('<int:event_id>/comments/', EventCommentListCreateView.as_view(), name='event-comments'),
]
