import logging

from django.conf import settings
from django.http import HttpResponseBadRequest, HttpResponseServerError
from django.template import loader
from django.views.decorators.csrf import requires_csrf_token

logger = logging.getLogger(__name__)


def _render_without_request(template_name: str, fallback: str) -> str:
    """
    Django renders the 400 and 500 pages without the request, since the
    context processors may be what failed, so the site name is passed in
    here, along with what base.html can't render without. Falls back to plain text in case the page itself can't render.
    """
    try:
        return loader.render_to_string(
            template_name, {"SITE_NAME": settings.SITE_NAME, "PAGE_URL": ""}
        )
    except Exception:
        logger.exception("Couldn't render %s", template_name)
        return fallback


@requires_csrf_token
def bad_request(request, exception):
    return HttpResponseBadRequest(
        _render_without_request("400.html", "<h1>Bad Request (400)</h1>")
    )


@requires_csrf_token
def server_error(request):
    return HttpResponseServerError(
        _render_without_request("500.html", "<h1>Server Error (500)</h1>")
    )
