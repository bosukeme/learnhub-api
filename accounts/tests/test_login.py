from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()


class LoginAPITestCase(APITestCase):

    def setUp(self):
        self.login_url = reverse("token_obtain_pair", kwargs={"version": "v1"})
        self.refresh_url = reverse("token_refresh", kwargs={"version": "v1"})
        self.user = User.objects.create_user(
            username="student1",
            email="student1@test.com",
            password="StrongPass123@",
            role="student",
        )

    def test_user_can_login_successfully(self):
        payload = {
            "username": "student1",
            "password": "StrongPass123@",
        }

        response = self.client.post(
            self.login_url,
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_login_with_invalid_credentials_fails(self):
        payload = {
            "username": "student1",
            "password": "WrongPassword",
        }

        response = self.client.post(
            self.login_url,
            payload,
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_can_refresh_token(self):

        payload = {
            "username": "student1",
            "password": "StrongPass123@",
        }

        login_response = self.client.post(
            self.login_url,
            payload,
            format="json",
        )

        refresh_token = login_response.data['refresh']

        response = self.client.post(
            self.refresh_url,
            {"refresh": refresh_token},
            format="json",
        )

        self.assertIn("access", response.data)
