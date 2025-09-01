from django.urls import path
from .views import AnnouncementListCreateView

urlpatterns = [
    path('announcements/', AnnouncementListCreateView.as_view(), name='announcement-list-create'),
]
