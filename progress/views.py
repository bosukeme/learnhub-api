from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from drf_spectacular.utils import extend_schema

from .models import LessonProgress
from .serializers import LessonProgressSerializer
from .services import calculate_course_completion

from courses.models import Course
from courses.permissions import IsStudent, IsInstructor
from enrollments.models import Enrollment


@extend_schema(tags=["Progress"])
class LessonProgressViewSet(ModelViewSet):
    serializer_class = LessonProgressSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return LessonProgress.objects.filter(student=self.request.user)

    def perform_create(self, serializer):
        lesson = serializer.validated_data["lesson"]
        course = lesson.module.course

        if not Enrollment.objects.filter(
            student=self.request.user,
            course=course
        ).exists():
            raise PermissionDenied("You are not enrolled in this course.")

        serializer.save(student=self.request.user)


@extend_schema(tags=["Progress"])
class CourseCompletionAPIView(APIView):
    permission_classes = [IsAuthenticated, IsStudent]

    def get(self, request, *args, **kwargs):

        course_id = kwargs['course_id']

        student = request.user

        if not Enrollment.objects.filter(
            student=student,
            course_id=course_id
        ).exists():
            return Response(
                {"detail": "You are not enrolled in this course."},
                status=403
            )

        course = Course.objects.get(id=course_id)
        completion = calculate_course_completion(student, course)

        return Response({
            "course_id": course.id,
            "completion_percentage": completion
        })


@extend_schema(tags=["Progress"])
class InstructorCourseProgressAPIView(APIView):
    permission_classes = [IsAuthenticated, IsInstructor]

    def get(self, request, *args, **kwargs):

        course_id = kwargs['course_id']

        course = Course.objects.get(id=course_id)

        if course.instructor != request.user:
            return Response({"detail": "Forbidden"}, status=403)

        enrollments = Enrollment.objects.filter(course=course)

        data = []
        for enrollment in enrollments:
            completion = calculate_course_completion(
                enrollment.student,
                course
            )
            data.append({
                "student_id": enrollment.student.id,
                "student_username": enrollment.student.username,
                "completion_percentage": completion,
                "completed": enrollment.completed,
            })

        return Response(data)
