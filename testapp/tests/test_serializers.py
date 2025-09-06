from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer
from decimal import Decimal


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'input1': '5.0',
            'input2': '3.0',
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['input1'], Decimal('5.0'))
        self.assertEqual(validated_data['input2'], Decimal('3.0'))
        self.assertEqual(validated_data['operation'], 'add')
        
        calculation = serializer.save()
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_serializer_invalid_data(self):
        data = {
            'input1': 'abc',
            'input2': '3.0',
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)  # Updated assertion
        self.assertEqual(serializer.errors['non_field_errors'][0], 'input1 and input2 must be numbers.')