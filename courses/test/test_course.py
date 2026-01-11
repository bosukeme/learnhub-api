from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse


from django.contrib.auth import get_user_model
from courses.models import Course

User = get_user_model()


class CourseAPITestCase(APITestCase):

    def setUp(self):
        self.instructor = User.objects.create_user(
            username="instructor",
            password="Pass123@",
            role="instructor",
        )

        self.student = User.objects.create_user(
            username="student",
            password="Pass123@",
            role="student",
        )

        self.course1 = Course.objects.create(
            instructor=self.instructor,
            title="Public Course",
            description="Visible to all",
            is_published=True,
        )
        self.course2 = Course.objects.create(
            instructor=self.instructor,
            title="Draft Course",
            description="Not published",
            is_published=False,
        )

        self.list_url = reverse("course-list", kwargs={"version": "v1"})
        self.detail_url = lambda pk: reverse(
            "course-detail", kwargs={"pk": pk, "version": "v1"})

    def test_instructor_can_create_course(self):
        self.client.force_authenticate(user=self.instructor)

        payload = {
            "title": "DRF Mastery",
            "description": "Learn DRF deeply",
            "is_published": True,
        }

        response = self.client.post(
            self.list_url,
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Course.objects.count(), 3)
        self.assertEqual(response.data['title'], payload['title'])

    def test_student_cannot_create_course(self):
        self.client.force_authenticate(user=self.student)

        payload = {
            "title": "Hack Course",
            "description": "Should fail",
        }

        response = self.client.post(
            self.list_url,
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    # ---------------- LIST ----------------

    def test_list_courses_shows_only_published_for_public(self):
        self.client.logout()
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "Public Course")

    # ---------------- RETRIEVE ----------------
    def test_retrieve_published_course_public(self):
        self.client.logout()
        response = self.client.get(self.detail_url(self.course1.pk))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Public Course")

    def test_retrieve_unpublished_course_forbidden_for_student(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.get(self.detail_url(self.course2.pk))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_retrieve_unpublished_course_allowed_for_instructor_owner(self):
        self.client.force_authenticate(user=self.instructor)
        response = self.client.get(self.detail_url(self.course2.pk))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Draft Course")

    # ---------------- UPDATE ----------------
    def test_instructor_can_update_own_course(self):
        self.client.force_authenticate(user=self.instructor)
        payload = {"title": "Updated Title",
                   "description": "Updated", "is_published": True}
        response = self.client.put(self.detail_url(
            self.course2.pk), payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.course2.refresh_from_db()
        self.assertEqual(self.course2.title, "Updated Title")

    def test_student_cannot_update_course(self):
        self.client.force_authenticate(user=self.student)
        payload = {"title": "Malicious Update"}
        response = self.client.put(self.detail_url(
            self.course1.pk), payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_instructor_cannot_update_other_instructors_course(self):
        other_instructor = User.objects.create_user(
            username="other",
            password="Pass123@",
            role="instructor",
        )
        self.client.force_authenticate(user=other_instructor)
        payload = {"title": "Hack Attempt"}
        response = self.client.put(self.detail_url(
            self.course1.pk), payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ---------------- DELETE ----------------
    def test_instructor_can_delete_own_course(self):
        self.client.force_authenticate(user=self.instructor)
        response = self.client.delete(self.detail_url(self.course2.pk))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Course.objects.filter(pk=self.course2.pk).exists())

    def test_student_cannot_delete_course(self):
        self.client.force_authenticate(user=self.student)
        response = self.client.delete(self.detail_url(self.course1.pk))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_instructor_cannot_delete_other_instructors_course(self):
        other_instructor = User.objects.create_user(
            username="other",
            password="Pass123@",
            role="instructor",
        )
        self.client.force_authenticate(user=other_instructor)
        response = self.client.delete(self.detail_url(self.course1.pk))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
