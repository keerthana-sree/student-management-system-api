from rest_framework import viewsets, permissions
from rest_framework.authentication import TokenAuthentication
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Student
from .serializers import StudentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    """
    ModelViewSet for performing CRUD operations on Student records.
    Provides GET /students/, GET /students/{id}/, POST /students/, 
    PUT /students/{id}/, and DELETE /students/{id}/.
    
    Authentication:
        - Token Authentication is required for all requests.
    
    Filtering/Searching/Ordering:
        - Filter by department: ?department=Computer Science
        - Search by student name: ?search=John
        - Order by created_at: ?ordering=created_at (or ?ordering=-created_at)
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    
    # Configure filtering, searching, and ordering
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['department']
    search_fields = ['name']
    ordering_fields = ['created_at']
    ordering = ['created_at']  # Default ordering
