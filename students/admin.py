from django.contrib import admin
from .models import Student


# Register Student model so it appears in the Django admin interface
admin.site.register(Student)