from unittest.mock import patch

from django.conf import settings
from django.http import HttpResponse
from django.test import RequestFactory

from common.middleware import noindex_outside_production
from common.tests.base import TestCase


class noindex_outside_production__TestCase(TestCase):
    def get_response(self):
        middleware = noindex_outside_production(lambda request: HttpResponse())
        return middleware(RequestFactory().get("/"))

    @patch.object(settings, "ENVIRONMENT", "STAGING")
    def test_blocks_indexing_outside_production(self):
        self.assertEqual(self.get_response()["X-Robots-Tag"], "noindex, nofollow")

    @patch.object(settings, "ENVIRONMENT", "PRODUCTION")
    def test_allows_indexing_in_production(self):
        self.assertNotIn("X-Robots-Tag", self.get_response())
