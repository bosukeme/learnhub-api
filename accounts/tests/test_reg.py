from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase


User = get_user_model()


class RegisterTestCase(APITestCase):

    def setUp(self):

        self.register_url = reverse("register", kwargs={"version": "v1"})

        self.valid_payload = {
            "username": "student1",
            "email": "student1@student1.com",
            "password": "student1123@",
            "password2": "student1123@",
            "role": "student"
        }

    def test_user_can_register_successfully(self):

        response = self.client.post(
            self.register_url,
            self.valid_payload,
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="student1").exists())

        user = User.objects.get(username="student1")
        self.assertEqual(user.role, self.valid_payload['role'])
        self.assertTrue(user.email, self.valid_payload['email'])
        self.assertTrue(user.check_password("student1123@"))

    def test_password_mismatch_fails(self):
        payload = self.valid_payload.copy()

        payload['password2'] = "wrongpassword"

        response = self.client.post(
            self.register_url,
            payload,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("password", response.data)

    def test_missing_role_is_auto_assigned(self):
        payload = self.valid_payload.copy()
        payload.pop("role")

        response = self.client.post(
            self.register_url,
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["role"], "student")

    def test_duplicate_username_fails(self):
        User.objects.create_user(
            username="student1",
            email="student1@student1.com",
            password="student1123@",
            role="student",
        )

        response = self.client.post(
            self.register_url,
            self.valid_payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
