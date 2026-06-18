from rest_framework import status
from rest_framework.test import APITestCase

from .models import Student


# Unit tests for the Student Performance REST API endpoints
class StudentAPITestCase(APITestCase):

    # Create one sample student before each test runs
    def setUp(self):
        self.student = Student.objects.create(
            gender='male',
            race_ethnicity='group A',
            parental_education="bachelor's degree",
            lunch='standard',
            test_preparation_course='completed',
            math_score=85,
            reading_score=90,
            writing_score=88
        )

    # Test GET request for listing all students
    def test_get_all_students(self):
        response = self.client.get('/api/students/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test GET request for retrieving one student by ID
    def test_get_single_student(self):
        response = self.client.get(f'/api/students/{self.student.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test POST request for creating a new student
    def test_create_student(self):
        data = {
            "gender": "female",
            "race_ethnicity": "group B",
            "parental_education": "master's degree",
            "lunch": "standard",
            "test_preparation_course": "completed",
            "math_score": 90,
            "reading_score": 91,
            "writing_score": 92
        }

        response = self.client.post('/api/students/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    # Test PUT request for updating an existing student
    def test_update_student(self):
        data = {
            "gender": "male",
            "race_ethnicity": "group A",
            "parental_education": "bachelor's degree",
            "lunch": "standard",
            "test_preparation_course": "completed",
            "math_score": 99,
            "reading_score": 98,
            "writing_score": 97
        }

        response = self.client.put(
            f'/api/students/{self.student.id}/',
            data
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test DELETE request for removing one student
    def test_delete_student(self):
        response = self.client.delete(
            f'/api/students/{self.student.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

    # Test endpoint that returns top-performing students
    def test_top_students(self):
        response = self.client.get('/api/top-students/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test endpoint that calculates average scores
    def test_average_scores(self):
        response = self.client.get('/api/average-scores/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test endpoint that filters students who completed preparation
    def test_preparation_completed(self):
        response = self.client.get('/api/preparation-completed/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test endpoint that groups performance by gender
    def test_performance_by_gender(self):
        response = self.client.get('/api/performance-by-gender/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test bonus endpoint that returns high-achieving students
    def test_high_achievers(self):
        response = self.client.get('/api/high-achievers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test bonus endpoint that filters free/reduced lunch students
    def test_free_lunch_students(self):
        response = self.client.get('/api/free-lunch-students/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # Test bonus endpoint that groups results by parental education
    def test_performance_by_parent_education(self):
        response = self.client.get(
            '/api/performance-by-parent-education/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )