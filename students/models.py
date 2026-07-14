from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator

class Student(models.Model):
    """
    Model representing a Student in the system.
    """
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, blank=False, null=False)
    age = models.IntegerField(
        validators=[
            MinValueValidator(18, message="Age must be between 18 and 60."),
            MaxValueValidator(60, message="Age must be between 18 and 60.")
        ]
    )
    email = models.EmailField(unique=True, blank=False, null=False)
    department = models.CharField(max_length=100, blank=False, null=False)
    phone = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message="Phone number must contain exactly 10 digits."
            )
        ]
    )
    address = models.TextField(blank=False, null=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.name} - {self.department}"
