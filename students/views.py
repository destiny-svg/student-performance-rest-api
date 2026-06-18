import sys
import django
import rest_framework

from django.db.models import Avg, Count
from django.http import HttpResponse
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer

# Homepage displaying project information and API hyperlinks
def home(request):
    html = f"""
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            background-color: #f4f7fb;
            color: #1f2937;
            line-height: 1.6;
        }}

        .header {{
            background-color: #2dd4bf;
            padding: 18px 28px;
            display: flex;
            align-items: center;
            gap: 14px;
        }}

        .logo {{
            font-size: 34px;
        }}

        .header h1 {{
            margin: 0;
            font-size: 30px;
            color: #102a43;
        }}

        .nav {{
            background-color: #2563eb;
            padding: 12px 28px;
        }}

        .nav a {{
            color: white;
            margin-right: 22px;
            text-decoration: none;
            font-weight: bold;
        }}

        .container {{
            padding: 25px 35px;
        }}

        .card {{
            padding: 8px 0;
        }}

        h2 {{
            color: #1e3a8a;
            margin-top: 0;
        }}

        a {{
            text-decoration: none;
            color: #2563eb;
            font-weight: 500;
        }}

        a:hover {{
            text-decoration: underline;
        }}

        pre {{
            background-color: #eef2ff;
            padding: 10px 14px;
            border-radius: 6px;
            display: inline-block;
        }}

        .footer {{
            background-color: #99f6e4;
            padding: 18px 35px;
            font-weight: bold;
        }}
    </style>

    <div class="header">
        <div class="logo">🎓📊</div>
        <h1>Student Performance REST API</h1>
    </div>

    <div class="nav">
        <a href="/">Home</a>
        <a href="/api/students/">Students API</a>
        <a href="/api/top-students/">Top Students</a>
        <a href="/admin/">Admin</a>
    </div>

    <div class="container">

        <div class="card">
            <h2>CM3035 Advanced Web Development</h2>
            <p>This REST API stores and analyses student performance data using Django, Django REST Framework and SQLite3.</p>
        </div>

        <div class="card">
            <h2>Admin Login</h2>
            <p><strong>Admin URL:</strong> <a href="/admin/">/admin/</a></p>
            <p><strong>Username:</strong> admin</p>
            <p><strong>Password:</strong> admin123456</p>
        </div>

        <div class="card">
            <h2>REST API Endpoints</h2>
            <ul>
                <li><a href="/api/students/">GET/POST - List all students or add a new student</a></li>
                <li><a href="/api/students/1/">GET/PUT/DELETE - Retrieve, update or delete one student</a></li>
                <li><a href="/api/top-students/">GET - Top performing students</a></li>
                <li><a href="/api/average-scores/">GET - Average scores by subject</a></li>
                <li><a href="/api/preparation-completed/">GET - Students who completed test preparation</a></li>
                <li><a href="/api/performance-by-gender/">GET - Average performance grouped by gender</a></li>
                <li><a href="/api/high-achievers/">GET - High achievers with average score of 80 or above</a></li>
                <li><a href="/api/free-lunch-students/">GET - Students receiving free/reduced lunch</a></li>
                <li><a href="/api/performance-by-parent-education/">GET - Average performance grouped by parental education</a></li>
            </ul>
        </div>

        <div class="card">
            <h2>Project Environment</h2>
            <ul>
                <li>Python version: {sys.version.split()[0]}</li>
                <li>Django version: {django.get_version()}</li>
                <li>Django REST Framework version: {rest_framework.__version__}</li>
                <li>Database: SQLite3</li>
            </ul>
        </div>

        <div class="card">
            <h2>CSV Data Loading</h2>
            <p><strong>CSV file location:</strong> students/data/students_performance.csv</p>
            <p><strong>Data loading script:</strong> load_data.py</p>
            <pre>python load_data.py</pre>
        </div>

        <div class="card">
            <h2>Unit Testing</h2>
            <p><strong>Test file:</strong> students/tests.py</p>
            <pre>python manage.py test</pre>
        </div>

    </div>

    <div class="footer">
        Author: Destiny Oaikhena. Module: CM3035 Advanced Web Development.
    </div>
    """

    return HttpResponse(html)

# CRUD endpoint for listing all students and creating new students
class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all().order_by('id')
    serializer_class = StudentSerializer

# CRUD endpoint for retrieving, updating and deleting a single student
class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# Analytics endpoint returning the top 10 students
@api_view(['GET'])
def top_students(request):
    students = Student.objects.all()
    sorted_students = sorted(
        students,
        key=lambda student: (
            student.math_score + student.reading_score + student.writing_score
        ) / 3,
        reverse=True
    )[:10]

    serializer = StudentSerializer(sorted_students, many=True)
    return Response(serializer.data)

# Calculate average scores for all subjects
@api_view(['GET'])
def average_scores(request):
    averages = Student.objects.aggregate(
        average_math_score=Avg('math_score'),
        average_reading_score=Avg('reading_score'),
        average_writing_score=Avg('writing_score')
    )
    return Response(averages)

# Return students who completed the test preparation course
@api_view(['GET'])
def preparation_completed(request):
    students = Student.objects.filter(
        test_preparation_course__iexact='completed'
    ).order_by('-math_score')

    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

# Group average performance statistics by gender
@api_view(['GET'])
def performance_by_gender(request):
    data = Student.objects.values('gender').annotate(
        student_count=Count('id'),
        average_math_score=Avg('math_score'),
        average_reading_score=Avg('reading_score'),
        average_writing_score=Avg('writing_score')
    ).order_by('gender')

    return Response(data)

# Bonus endpoint returning students with average score >= 80
@api_view(['GET'])
def high_achievers(request):
    students = Student.objects.all()
    high_achievers_list = []

    for student in students:
        average = (
            student.math_score +
            student.reading_score +
            student.writing_score
        ) / 3

        if average >= 80:
            high_achievers_list.append(student)

    serializer = StudentSerializer(high_achievers_list, many=True)
    return Response(serializer.data)

# Bonus endpoint returning students receiving free or reduced lunch
@api_view(['GET'])
def free_lunch_students(request):
    students = Student.objects.filter(
        lunch__iexact='free/reduced'
    ).order_by('-math_score')

    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

# Bonus endpoint grouping performance by parental education level
@api_view(['GET'])
def performance_by_parent_education(request):
    data = Student.objects.values('parental_education').annotate(
        student_count=Count('id'),
        average_math_score=Avg('math_score'),
        average_reading_score=Avg('reading_score'),
        average_writing_score=Avg('writing_score')
    ).order_by('parental_education')

    return Response(data)