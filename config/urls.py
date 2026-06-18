from django.contrib import admin
from django.urls import path, include


# Main URL configuration for the Student Performance REST API project
urlpatterns = [

    # Route for the Django admin interface
    path('admin/', admin.site.urls),

    # Include all application URLs from the students app
    path('', include('students.urls')),
]