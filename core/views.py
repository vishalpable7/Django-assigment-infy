from rest_framework import generics
from django.shortcuts import get_object_or_404
from .models import Dataset, DataElement
from .serializers import DatasetSerializer, DataElementSerializer

class DatasetListCreateAPIView(generics.ListCreateAPIView):
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer


class DatasetRetrieveAPIView(generics.RetrieveAPIView):
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer


class DataElementListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = DataElementSerializer

    def get_queryset(self):
        return DataElement.objects.filter(dataset_id=self.kwargs['dataset_id'])

    def perform_create(self, serializer):
        dataset = get_object_or_404(Dataset, id=self.kwargs['dataset_id'])
        serializer.save(dataset=dataset)
