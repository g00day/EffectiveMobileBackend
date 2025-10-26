from rest_framework.test import APITestCase

from .models import Account

from .utils import JWTDecode

from django.urls import reverse

from rest_framework import status



TEST_PASSWORD = "test1111"
TEST_EMAIL = "test@testcase.com"
TEST_NAME = "Peter"
TEST_SURNAME = "Parker"


def set_password(user):
    user.set_password(TEST_PASSWORD)
    user.save()


class RegistrationTest(APITestCase):

    def setUp(self):
        self.data = {
            "user_data": {
                "email": TEST_EMAIL,
                "password": TEST_PASSWORD,
                "name": "Peter",
                "surname": "Parker"
            }
        }
        self.url = reverse("Register")

    def test_registration(self):
        response = self.client.post(self.url, self.data, format='json')

        accounts_quantity = Account.objects.filter(email=TEST_EMAIL).count()

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(accounts_quantity, 1)


class AuthenticationTest(APITestCase):

    def setUp(self):
        self.url = reverse("Authentication")
        self.data = {
            "auth_data" : {
                "email": TEST_EMAIL,
                "password": TEST_PASSWORD,
            }
        }

        self.account = Account.objects.create(username=TEST_EMAIL, email=TEST_EMAIL,)
        set_password(self.account)

    def test_authentication(self):
        response = self.client.post(self.url, data=self.data, format='json')

        decoded_payload = JWTDecode.decode(JWTDecode, token=response.data["token"])

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(decoded_payload["id"], str(self.account.id))


class AccountTest(APITestCase):

    def setUp(self):
        self.account = Account.objects.create(username=TEST_EMAIL, email=TEST_EMAIL, name=TEST_NAME, surname=TEST_SURNAME)
        set_password(self.account)

        self.token = self.account.get_token

        self.url = reverse("Account", kwargs={"id": self.account.id})
        self.data = {
            "email": "arseniy.mim@gmail.com",
            "name": "Arseniy",
            "surname": "Verkhov"
        }

    def test_reading_account(self):
        response = self.client.get(self.url, format='json')

        self.assertEqual(response.data["email"], TEST_EMAIL)
        self.assertEqual(response.data["name"], TEST_NAME)
        self.assertEqual(response.data["surname"], TEST_SURNAME)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_editing_account(self):
        self.client.credentials(HTTP_AUTHORIZATION=self.token)
        response = self.client.put(self.url, data=self.data)

        updated_account = Account.objects.get(id=self.account.id)

        self.assertEqual(response.status_code, status.HTTP_202_ACCEPTED)
        self.assertEqual(updated_account.name, "Arseniy")
        self.assertEqual(updated_account.surname, "Verkhov")
        self.assertEqual(updated_account.email, "arseniy.mim@gmail.com")

    def test_deleting_account(self):
        self.client.credentials(HTTP_AUTHORIZATION=self.token)
        response = self.client.delete(self.url, format="json")

        updated_account = Account.objects.get(id=self.account.id)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(updated_account.is_active, False)


        