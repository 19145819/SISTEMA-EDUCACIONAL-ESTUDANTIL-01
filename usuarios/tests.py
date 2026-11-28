from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class UsuarioAPITestCase(APITestCase):
    def test_retorna_json_usuarios_passo_2(self):
        response = self.client.get(reverse("api_usuarios"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.json(),
            [
                {"nome": "Carlos", "email": "carlos@email.com"},
                {"nome": "João", "email": "joao@email.com"},
            ],
        )