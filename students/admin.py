from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """
    Admin configuration for Student model list, filters, and searches.
    """
    list_display = ('id', 'name', 'email', 'department', 'phone', 'created_at')
    list_filter = ('department', 'created_at')
    search_fields = ('name', 'email', 'phone')
    ordering = ('created_at',)
    readonly_fields = ('created_at', 'updated_at')
