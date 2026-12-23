from rest_framework.test import APITestCase


class AddressApiTests(APITestCase):
    fixtures = ["demo.json"]

    def test_list(self):
        response = self.client.get("/api/addresses/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 3)

    def test_detail(self):
        response = self.client.get("/api/addresses/1/")
        self.assertEqual(
            response.json()["full_address"], "г. Вологда, ул. Гончарная, д. 4а"
        )

    def test_read_only(self):
        response = self.client.post("/api/addresses/", {})
        self.assertEqual(response.status_code, 405)
