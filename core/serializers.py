from rest_framework import serializers
from .models import Dataset, DataElement

class DataElementSerializer(serializers.ModelSerializer):
    class Meta:
        model = DataElement
        fields = '__all__'


class DatasetSerializer(serializers.ModelSerializer):
    data_elements = DataElementSerializer(many=True, read_only=True)

    class Meta:
        model = Dataset
        fields = ['id', 'name', 'description', 'created_at', 'data_elements']
