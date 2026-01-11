from rest_framework import serializers
from django.utils import timezone

from .models import LessonProgress
from .services import (
    calculate_course_completion, mark_course_completed_if_needed
)


class LessonProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonProgress
        fields = ["id", "lesson", "completed", "completed_at"]
        read_only_fields = ["completed_at"]

    def update(self, instance, validated_data):
        completed = validated_data.get("completed", instance.completed)

        instance = super().update(instance, validated_data)

        if completed and instance.completed_at is None:
            instance.completed_at = timezone.now()
            instance.save(update_fields=["completed_at"])

        if not completed:
            instance.completed_at = None
            instance.save(update_fields=["completed_at"])

        if instance.completed:
            student = instance.student
            course = instance.lesson.module.course

            completion = calculate_course_completion(student, course)
            mark_course_completed_if_needed(student, course, completion)

        return instance


class CourseCompletionSerializer(serializers.Serializer):
    course_id = serializers.IntegerField()
    completion_percentage = serializers.FloatField()
