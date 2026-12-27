from django.test import RequestFactory, override_settings

from common.tests.base import TestCase
from common.views import bad_request, server_error


@override_settings(SITE_NAME="Foobar")
class error_pages__TestCase(TestCase):
    def test_missing_pages_get_the_site_layout_and_stay_out_of_search(self):
        response = self.client.get("/no-such-page/")

        self.assertContains(
            response, "<title>Page not found · Foobar</title>", status_code=404
        )
        self.assertContains(
            response, '<meta name="robots" content="noindex" />', status_code=404
        )
        self.assertNotContains(response, 'rel="canonical"', status_code=404)

    def test_server_and_bad_request_errors_render_without_the_request_context(self):
        request = RequestFactory().get("/")

        for response, text in [
            (server_error(request), "Something went wrong on our side."),
            (bad_request(request, None), "Something was wrong with that link."),
        ]:
            with self.subTest(text=text):
                self.assertContains(response, text, status_code=response.status_code)
                self.assertContains(
                    response,
                    "· Foobar</title>",
                    status_code=response.status_code,
                )
