from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='add'
        )
        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.input2, Decimal('3.0000000000'))
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

    def test_model_validation(self):
        calculation = Calculation(
            input1=Decimal('10.0000000000'),
            input2=Decimal('0.0000000000'),
            operation='divide'
        )
        calculation.save()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Cannot divide by zero.")

    def test_model_methods(self):
        calculation = Calculation(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='add'
        )
        calculation.calculate()
        self.assertEqual(calculation.result, Decimal('8.0000000000'))
        self.assertIsNone(calculation.error)

        calculation.input1 = Decimal('10.0000000000')
        calculation.input2 = Decimal('2.0000000000')
        calculation.operation = 'divide'
        calculation.calculate()
        self.assertEqual(calculation.result, Decimal('5.0000000000'))
        self.assertIsNone(calculation.error)

        calculation.input2 = Decimal('0.0000000000')
        calculation.calculate()
        self.assertIsNone(calculation.result)
        self.assertEqual(calculation.error, "Cannot divide by zero.")
        
        calculation.input1 = Decimal('5.0000000000')
        calculation.input2 = Decimal('3.0000000000')
        calculation.operation = 'subtract'
        calculation.calculate()
        self.assertEqual(calculation.result, Decimal('2.0000000000'))
        self.assertIsNone(calculation.error)
        
        calculation.input1 = Decimal('5.0000000000')
        calculation.input2 = Decimal('3.0000000000')
        calculation.operation = 'multiply'
        calculation.calculate()
        self.assertEqual(calculation.result, Decimal('15.0000000000'))
        self.assertIsNone(calculation.error)