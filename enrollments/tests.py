from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth import get_user_model
from courses.models import Course, Module, Lesson
from enrollments.models import Enrollment

User = get_user_model()


class EnrollmentTestCase(APITestCase):

    def setUp(self):
        self.instructor = User.objects.create_user(
            username="instructor",
            password="Pass123@",
            role="instructor"
        )
        self.student = User.objects.create_user(
            username="student",
            password="Pass123@",
            role="student"
        )

        self.course = Course.objects.create(
            instructor=self.instructor,
            title="DRF Mastery",
            description="Advanced",
            is_published=True
        )

        self.module = Module.objects.create(
            course=self.course,
            title="Module 1"
        )

        self.lesson = Lesson.objects.create(
            module=self.module,
            title="Lesson 1",
            content="Intro"
        )

    def test_student_can_enroll(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.post(
            reverse("enrollment-list", kwargs={"version": "v1"}),
            {"course": self.course.id},
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Enrollment.objects.count(), 1)

    def test_instructor_cannot_enroll(self):
        self.client.force_authenticate(user=self.instructor)
        response = self.client.post(
            reverse("enrollment-list", kwargs={"version": "v1"}),
            {"course": self.course.id},
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
