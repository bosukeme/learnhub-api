from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth import get_user_model
from courses.models import Course, Module, Lesson
from progress.models import LessonProgress

User = get_user_model()


class ProgressTestCase(APITestCase):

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

    def test_student_can_mark_lesson_complete(self):
        self.client.force_authenticate(user=self.student)

        progress = LessonProgress.objects.create(
            student=self.student,
            lesson=self.lesson
        )

        response = self.client.patch(
            reverse("lesson-progress-detail",
                    kwargs={"pk": progress.pk, "version": "v1"}),
            {"completed": True},
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        progress.refresh_from_db()
        self.assertTrue(progress.completed)
        self.assertIsNotNone(progress.completed_at)
