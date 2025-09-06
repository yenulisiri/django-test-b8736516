from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=20, decimal_places=10, default=0)
    input2 = models.DecimalField(max_digits=20, decimal_places=10, default=0)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ], default='add')
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    error = models.CharField(max_length=255, blank=True, null=True)

    def calculate(self):
        try:
            if self.operation == 'add':
                self.result = self.input1 + self.input2
            elif self.operation == 'subtract':
                self.result = self.input1 - self.input2
            elif self.operation == 'multiply':
                self.result = self.input1 * self.input2
            elif self.operation == 'divide':
                if self.input2 == 0:
                    raise ZeroDivisionError("Cannot divide by zero.")
                self.result = self.input1 / self.input2
            self.error = None
        except ZeroDivisionError as e:
            self.result = None
            self.error = str(e)
        except Exception as e:
            self.result = None
            self.error = "An unexpected error occurred: " + str(e)

    def save(self, *args, **kwargs):
        self.calculate()
        super().save(*args, **kwargs)