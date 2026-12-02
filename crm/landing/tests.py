from django.conf import settings
from django.test import TestCase, override_settings

from main.models import Company, User


@override_settings(SECURE_SSL_REDIRECT=False, ALLOWED_HOSTS=['*'])
class SuperadminPaginationTests(TestCase):
    """Firmalar 15 tadan oshganda birinchi va oxirgi sahifa 500 berardi."""

    def setUp(self):
        for i in range(20):
            Company.objects.create(name=f"Firma {i}", subdomain=f"firma{i}")
        admin = User.objects.create_superuser(username="root", password="test-pass-123", type="ega")
        self.client.force_login(admin, backend=settings.AUTHENTICATION_BACKENDS[0])

    def test_birinchi_va_oxirgi_sahifa_ochiladi(self):
        for url in ("/billing/", "/billing/?page=2", "/companies/", "/companies/?page=2"):
            with self.subTest(url=url):
                response = self.client.get(url, headers={"host": "admin.localhost"})
                self.assertEqual(response.status_code, 200)
