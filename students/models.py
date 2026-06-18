from django.db import models


# Model representing one student record from the dataset
class Student(models.Model):

    # Available options for gender field
    gender_choices = [
        ('male', 'Male'),
        ('female', 'Female')
    ]

    # Student gender
    gender = models.CharField(
        max_length=10,
        choices=gender_choices
    )

    # Student race/ethnicity group
    race_ethnicity = models.CharField(max_length=50)

    # Highest level of parental education
    parental_education = models.CharField(max_length=100)

    # Lunch type (standard or free/reduced)
    lunch = models.CharField(max_length=50)

    # Test preparation course status
    test_preparation_course = models.CharField(max_length=50)

    # Mathematics score
    math_score = models.IntegerField()

    # Reading score
    reading_score = models.IntegerField()

    # Writing score
    writing_score = models.IntegerField()

    # String representation shown in Django admin panel
    def __str__(self):
        return f"Student {self.id}"