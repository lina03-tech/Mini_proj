from django.urls import path
from .views import StudyMaterialListCreateView, StudyMaterialDetailView

urlpatterns = [
    path('materials/', StudyMaterialListCreateView.as_view(), name='material-list-create'),
    path('materials/<int:pk>/', StudyMaterialDetailView.as_view(), name='material-detail'),
]
