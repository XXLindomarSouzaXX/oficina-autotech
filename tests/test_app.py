import os
import sys
import unittest
import uuid

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app
from banco import inicializar_banco


class OficinaAutoTechTests(unittest.TestCase):
    def setUp(self):
        inicializar_banco()
        self.client = app.test_client()
        self.client.testing = True

    def test_login_and_cadastro_flow(self):
        response = self.client.post(
            "/login",
            data={"usuario": "admin", "senha": "123"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Menu", response.data)

        response = self.client.post(
            "/cadastro",
            data={
                "cliente": "Maria",
                "veiculo": "Civic",
                "placa": "ABC-1234",
                "servico": "Troca de óleo",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Cadastro realizado com sucesso!", response.data)

        response = self.client.post(
            "/pesquisa",
            data={"termo": "Maria"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Maria", response.data)

    def test_pagina_de_cadastro_de_usuario(self):
        response = self.client.get("/registrar-usuario")
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Criar conta", html)

    def test_registrar_usuario_e_logar(self):
        nome_usuario = f"novo_{uuid.uuid4().hex[:8]}"

        response = self.client.post(
            "/registrar-usuario",
            data={"usuario": nome_usuario, "senha": "1234"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Usuário cadastrado com sucesso!", html)

        response = self.client.post(
            "/login",
            data={"usuario": nome_usuario, "senha": "1234"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"OFICINA AUTOTECH", response.data)


if __name__ == "__main__":
    unittest.main()
