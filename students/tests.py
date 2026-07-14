from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token
from .models import Student

class StudentAPITests(APITestCase):
    """
    Test suite for Student Management System API.
    """
    def setUp(self):
        # Create a user and token for authentication
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        # API list endpoint URL
        self.list_url = reverse('student-list')
        
        # Setup initial student data
        self.student_data = {
            'name': 'John Doe',
            'age': 20,
            'email': 'john.doe@example.com',
            'department': 'Computer Science',
            'phone': '1234567890',
            'address': '123 Main St, Anytown'
        }
        self.student = Student.objects.create(**self.student_data)
        self.detail_url = reverse('student-detail', kwargs={'pk': self.student.id})

    def test_unauthenticated_request_fails(self):
        """
        Ensure unauthenticated requests are rejected with 401 Unauthorized.
        """
        self.client.credentials()  # Clear credentials
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_student_success(self):
        """
        Ensure we can create a new student with valid data.
        """
        data = {
            'name': 'Jane Smith',
            'age': 22,
            'email': 'jane.smith@example.com',
            'department': 'Electrical Engineering',
            'phone': '0987654321',
            'address': '456 Elm St, Othertown'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Student.objects.count(), 2)
        self.assertEqual(Student.objects.latest('created_at').name, 'Jane Smith')

    def test_validation_empty_name(self):
        """
        Ensure name cannot be empty or whitespace-only.
        """
        data = self.student_data.copy()
        data['name'] = '   '
        data['email'] = 'new.email@example.com'  # Avoid unique email clash
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)

    def test_validation_age_boundaries(self):
        """
        Ensure age must be between 18 and 60.
        """
        # Test age below 18
        data = self.student_data.copy()
        data['age'] = 17
        data['email'] = 'young@example.com'
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('age', response.data)

        # Test age above 60
        data['age'] = 61
        data['email'] = 'old@example.com'
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('age', response.data)

    def test_validation_phone_format(self):
        """
        Ensure phone number contains exactly 10 digits.
        """
        # Test 9 digits
        data = self.student_data.copy()
        data['phone'] = '123456789'
        data['email'] = 'phone9@example.com'
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        # Test 11 digits
        data['phone'] = '12345678901'
        data['email'] = 'phone11@example.com'
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        # Test non-digits
        data['phone'] = '123456789a'
        data['email'] = 'phonenon@example.com'
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_validation_email_uniqueness(self):
        """
        Ensure email must be unique.
        """
        data = self.student_data.copy()
        data['name'] = 'Another Name'
        # Reuse email 'john.doe@example.com'
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_retrieve_student(self):
        """
        Ensure we can retrieve a student's detail view.
        """
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], self.student.name)

    def test_update_student(self):
        """
        Ensure we can update a student record.
        """
        data = self.student_data.copy()
        data['name'] = 'John Doe Updated'
        response = self.client.put(self.detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, 'John Doe Updated')

    def test_delete_student(self):
        """
        Ensure we can delete a student record.
        """
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Student.objects.count(), 0)

    def test_filtering_and_searching(self):
        """
        Ensure we can filter by department and search by name.
        """
        # Create more students for test cases
        Student.objects.create(name='Jane Smith', age=25, email='jane@example.com', department='Mathematics', phone='1234567890', address='Addr 2')
        Student.objects.create(name='Bob Johnson', age=30, email='bob@example.com', department='Computer Science', phone='1234567890', address='Addr 3')

        # Filter by department
        response = self.client.get(self.list_url, {'department': 'Computer Science'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Results is inside pagination container
        self.assertEqual(len(response.data['results']), 2)

        # Search by name
        response = self.client.get(self.list_url, {'search': 'Jane'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], 'Jane Smith')
