from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth import get_user_model
from courses.models import Course, Module, Lesson
from enrollments.models import Enrollment
from progress.models import LessonProgress

User = get_user_model()


class CourseCompletionTestCase(APITestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username="student",
            password="Pass123@",
            role="student"
        )
        self.instructor = User.objects.create_user(
            username="instructor",
            password="Pass123@",
            role="instructor"
        )

        self.course = Course.objects.create(
            instructor=self.instructor,
            title="DRF Advanced",
            description="Test",
            is_published=True
        )

        module = Module.objects.create(course=self.course, title="Module 1")

        self.lesson1 = Lesson.objects.create(
            module=module, title="L1", content="x")
        self.lesson2 = Lesson.objects.create(
            module=module, title="L2", content="x")

        Enrollment.objects.create(student=self.student, course=self.course)

    def test_course_completion_percentage(self):
        self.client.force_authenticate(user=self.student)

        LessonProgress.objects.create(
            student=self.student,
            lesson=self.lesson1,
            completed=True
        )

        url = reverse("course-completion",
                      kwargs={"course_id": self.course.id, "version": "v1"})
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["completion_percentage"], 50.0)

    def test_unenrolled_student_cannot_view_completion(self):
        other_student = User.objects.create_user(
            username="other",
            password="Pass123@",
            role="student"
        )
        self.client.force_authenticate(user=other_student)

        url = reverse("course-completion",
                      kwargs={"course_id": self.course.id, "version": "v1"})
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_instructor_can_view_student_progress(self):
        self.client.force_authenticate(user=self.instructor)

        url = reverse(
            "instructor-course-progress",
            kwargs={"course_id": self.course.id, "version": "v1"}
        )
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_student_dashboard_lists_courses(self):
        self.client.force_authenticate(user=self.student)

        response = self.client.get(
            reverse("student-dashboard", kwargs={"version": "v1"}))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
