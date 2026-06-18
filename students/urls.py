from django.urls import path
from . import views


# URL patterns for the Student Performance REST API
urlpatterns = [

    # Homepage displaying project information and endpoint hyperlinks
    path('', views.home, name='home'),

    # CRUD endpoints
    path(
        'api/students/', views.StudentListCreateView.as_view(), name='student-list-create'
    ),

    path(
        'api/students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'
    ),

    # Analytics endpoints
    path(
        'api/top-students/', views.top_students, name='top-students'
    ),

    path(
        'api/average-scores/', views.average_scores, name='average-scores'
    ),

    path(
        'api/preparation-completed/', views.preparation_completed, name='preparation-completed'
    ),

    path(
        'api/performance-by-gender/', views.performance_by_gender, name='performance-by-gender'
    ),

    # Bonus endpoints
    path(
        'api/high-achievers/', views.high_achievers, name='high-achievers'
    ),

    path(
        'api/free-lunch-students/', views.free_lunch_students, name='free-lunch-students'
    ),

    path(
        'api/performance-by-parent-education/', views.performance_by_parent_education, name='performance-by-parent-education'
    ),

]