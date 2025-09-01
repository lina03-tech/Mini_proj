from django.urls import path
from .views import (
    PlacementPostListCreateView,
    PlacementPostDetailView,
    PlacementApplicationListCreateView,
)

urlpatterns = [
    path('', PlacementPostListCreateView.as_view(), name='placement-list-create'),
    path('<int:pk>/', PlacementPostDetailView.as_view(), name='placement-detail'),
    path('applications/', PlacementApplicationListCreateView.as_view(), name='placement-apply'),
]
