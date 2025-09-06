from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal
import json


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.list_url = reverse('calculation-list')
        self.create_url = reverse('calculation-create')

    def test_get_endpoint(self):
        Calculation.objects.create(input1=Decimal('10.0'), input2=Decimal('5.0'), operation='add')
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['input1'], '10.0000000000')
        self.assertEqual(response.data[0]['input2'], '5.0000000000')
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], '15.0000000000')
        self.assertIsNone(response.data[0]['error'])


    def test_post_endpoint(self):
        data = {
            'input1': '5.0',
            'input2': '3.0',
            'operation': 'add'
        }
        response = self.client.post(self.create_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.input2, Decimal('3.0000000000'))
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

        data = {
            'input1': 'abc',
            'input2': '3.0',
            'operation': 'add'
        }
        response = self.client.post(self.create_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertEqual(response.data['non_field_errors'][0], 'input1 and input2 must be numbers.')

        data = {
            'input1': '5.0',
            'input2': '0.0',
            'operation': 'divide'
        }
        response = self.client.post(self.create_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        calculation = Calculation.objects.first()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, 'Cannot divide by zero.')