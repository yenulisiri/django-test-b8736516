from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'error']
        read_only_fields = ['result', 'error']

    def validate(self, data):
        """
        Check that input1 and input2 are valid numbers.
        """
        try:
            float(data.get('input1',0))
            float(data.get('input2',0))
        except ValueError:
            raise serializers.ValidationError("input1 and input2 must be numbers.")
        return data