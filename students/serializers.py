from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    """
    Serializer to map the Student model instance into JSON format.
    Includes explicit custom validations to satisfy requirements.
    """
    class Meta:
        model = Student
        fields = [
            'id', 
            'name', 
            'age', 
            'email', 
            'department', 
            'phone', 
            'address', 
            'created_at', 
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_name(self, value):
        """
        Check that the name is not empty or whitespace-only.
        """
        if not value or not value.strip():
            raise serializers.ValidationError("Name cannot be empty.")
        return value.strip()

    def validate_age(self, value):
        """
        Validate that age is between 18 and 60.
        """
        if value < 18 or value > 60:
            raise serializers.ValidationError("Age should be between 18 and 60.")
        return value

    def validate_phone(self, value):
        """
        Validate that phone contains exactly 10 digits.
        """
        if not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError("Phone should contain exactly 10 digits.")
        return value
