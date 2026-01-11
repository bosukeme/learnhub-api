from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    LessonProgressViewSet, CourseCompletionAPIView,
    InstructorCourseProgressAPIView
)

router = DefaultRouter()

router.register(r"progress", LessonProgressViewSet, basename="lesson-progress")

urlpatterns = router.urls

urlpatterns += [
    path(
        "courses/<int:course_id>/completions/",
        CourseCompletionAPIView.as_view(),
        name="course-completion"
    ),
    path(
        "instructor/courses/<int:course_id>/progress/",
        InstructorCourseProgressAPIView.as_view(),
        name="instructor-course-progress"
    ),
]
