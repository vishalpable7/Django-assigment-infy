from django.urls import path
from .views import (
    DatasetListCreateAPIView,
    DatasetRetrieveAPIView,
    DataElementListCreateAPIView
)

urlpatterns = [
    path('datasets/', DatasetListCreateAPIView.as_view()),
    path('datasets/<int:pk>/', DatasetRetrieveAPIView.as_view()),
    path('datasets/<int:dataset_id>/data-elements/', DataElementListCreateAPIView.as_view()),
]
