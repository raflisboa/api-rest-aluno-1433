import unittest

from app import ALUNO_ID, SERVICO, TAG, app


class ApiAluno1433Test(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_identifica_aluno_1433(self):
        response = self.client.get("/health")

        self.assertEqual(ALUNO_ID, "1433")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["X-Service"], "api-aluno-1433")
        self.assertEqual(response.headers["X-Tag"], "aluno-1433")
        self.assertEqual(response.get_json()["servico"], SERVICO)
        self.assertEqual(response.get_json()["tag"], TAG)
        self.assertEqual(response.get_json()["status"], "indisponivel")


if __name__ == "__main__":
    unittest.main()
