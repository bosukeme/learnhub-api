from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from django.urls import reverse
from courses.models import Course, Module, Lesson

User = get_user_model()


class ModuleLessonAPITestCase(APITestCase):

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
            title="DRF Course",
            description="For testing",
            is_published=True
        )

    # -------- MODULE TESTS --------
    def test_instructor_can_create_module(self):
        self.client.force_authenticate(user=self.instructor)
        payload = {"title": "Module 1", "description": "Desc",
                   "order": 1, "course": self.course.id}
        response = self.client.post(
            reverse("module-list", kwargs={"version": "v1"}),
            payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Module.objects.count(), 1)

    def test_student_cannot_create_module(self):
        self.client.force_authenticate(user=self.student)
        payload = {"title": "Module Hack", "course": self.course.id}
        response = self.client.post(
            reverse("module-list", kwargs={"version": "v1"}),
            payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    # -------- LESSON TESTS --------
    def test_instructor_can_create_lesson(self):
        self.client.force_authenticate(user=self.instructor)
        module = Module.objects.create(course=self.course, title="Module 1")
        payload = {"title": "Lesson 1", "content": "Content",
                   "order": 1, "module": module.id}
        response = self.client.post(
            reverse("lesson-list", kwargs={"version": "v1"}),
            payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Lesson.objects.count(), 1)

    def test_student_cannot_create_lesson(self):
        self.client.force_authenticate(user=self.student)
        module = Module.objects.create(course=self.course, title="Module 1")
        payload = {"title": "Lesson Hack", "module": module.id}
        response = self.client.post(
            reverse("lesson-list", kwargs={"version": "v1"}),
            payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
