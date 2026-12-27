from django.test import RequestFactory, override_settings

from common.context_processors import environment, site
from common.tests.base import TestCase


class environment__TestCase(TestCase):
    def test_contains_expected_context(self):
        context = environment(RequestFactory().get("/"))
        self.assertIn("is_local", context)
        self.assertIn("is_production", context)
        self.assertIn("is_staging", context)
        self.assertIn("is_testing", context)


class site__TestCase(TestCase):
    @override_settings(SITE_NAME="Foobar", SITE_TAGLINE="Foos and bars")
    def test_exposes_site_name_and_tagline(self):
        context = site(RequestFactory().get("/"))
        self.assertEqual(context["SITE_NAME"], "Foobar")
        self.assertEqual(context["SITE_TAGLINE"], "Foos and bars")

    @override_settings(SITE_URL="https://foobar.example", OG_IMAGE="og-image.png")
    def test_exposes_absolute_page_and_social_image_urls(self):
        context = site(RequestFactory().get("/search/"))
        self.assertEqual(context["PAGE_URL"], "https://foobar.example/search/")
        self.assertEqual(
            context["OG_IMAGE_URL"], "https://foobar.example/assets/og-image.png"
        )

    @override_settings(OG_IMAGE="")
    def test_has_no_social_image_url_unless_one_is_set(self):
        self.assertEqual(site(RequestFactory().get("/"))["OG_IMAGE_URL"], "")
