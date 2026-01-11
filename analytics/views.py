from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema


from enrollments.models import Enrollment

from progress.services import calculate_course_completion


@extend_schema(tags=["Analytics"])
class StudentDashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        student = request.user
        enrollments = Enrollment.objects.filter(student=student)

        data = []
        for enrollment in enrollments:
            completion = calculate_course_completion(
                student,
                enrollment.course
            )
            data.append({
                "course_id": enrollment.course.id,
                "course_title": enrollment.course.title,
                "completion_percentage": completion,
                "completed": enrollment.completed,
            })

        return Response(data)
