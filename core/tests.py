from rest_framework.test import APITestCase
from .models import Dataset

class DatasetAPITest(APITestCase):
    def test_create_dataset(self):
        response = self.client.post('/api/datasets/', {
            'name': 'Customer',
            'description': 'Customer dataset'
        })
        self.assertEqual(response.status_code, 201)
