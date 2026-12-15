
import unittest
from app import app


class CloudForgeTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "Welcome to CloudForge DevOps Platform!",
            response.get_data(as_text=True)
        )

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["application"], "CloudForge")

    def test_about(self):
        response = self.client.get("/about")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertEqual(
            data["project"],
            "CloudForge DevOps Platform"
        )


if __name__ == "__main__":
    unittest.main()

