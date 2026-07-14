from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountsTests(TestCase):
    def test_register_view_creates_new_user(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "newuser",
                "email": "newuser@example.com",
                "password1": "strongpassword123",
                "password2": "strongpassword123",
            }
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_login_view_allows_valid_credentials(self):
        User.objects.create_user(
            username="loginuser",
            email="loginuser@example.com",
            password="loginpass123"
        )
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "loginuser", "password": "loginpass123"}
        )
        self.assertEqual(response.status_code, 302)
