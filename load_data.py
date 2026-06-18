import os
import django
import pandas as pd

# Configure Django settings before accessing models
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Initialise Django
django.setup()

# Import Student model
from students.models import Student


# Path to the CSV dataset
CSV_FILE_PATH = 'students/data/students_performance.csv'


# Function for importing student records into the database
def load_students():

    # Remove any existing records to avoid duplicates
    Student.objects.all().delete()

    # Read the CSV file into a pandas DataFrame
    data = pd.read_csv(CSV_FILE_PATH)

    # List used to store Student objects before bulk insertion
    students = []

    # Iterate through each row in the dataset
    for _, row in data.iterrows():

        # Create a Student object from the current row
        student = Student(
            gender=row['gender'],
            race_ethnicity=row['race_ethnicity'],
            parental_education=row['parental_education'],
            lunch=row['lunch'],
            test_preparation_course=row['test_preparation_course'],
            math_score=int(row['math_score']),
            reading_score=int(row['reading_score']),
            writing_score=int(row['writing_score']),
        )

        # Add object to list
        students.append(student)

    # Insert all student records into the database in one operation
    Student.objects.bulk_create(students)

    # Display number of imported records
    print(f"Successfully loaded {len(students)} student records.")


# Execute the loading function when this script is run directly
if __name__ == '__main__':
    load_students()