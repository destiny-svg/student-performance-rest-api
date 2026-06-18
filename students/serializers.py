from rest_framework import serializers
from .models import Student

# Serializer for Student model
class StudentSerializer(serializers.ModelSerializer):
    average_score = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = [
            'id',
            'gender',
            'race_ethnicity',
            'parental_education',
            'lunch',
            'test_preparation_course',
            'math_score',
            'reading_score',
            'writing_score',
            'average_score',
        ]

    # Calculate average score
    def get_average_score(self, obj):
        return round(
            (
                obj.math_score
                + obj.reading_score
                + obj.writing_score
            ) / 3,
            2
        )

    # Validate math score
    def validate_math_score(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                "Math score must be between 0 and 100."
            )
        return value

    # Validate reading score
    def validate_reading_score(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                "Reading score must be between 0 and 100."
            )
        return value

    # Validate writing score
    def validate_writing_score(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                "Writing score must be between 0 and 100."
            )
        return value