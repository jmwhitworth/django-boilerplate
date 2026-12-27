from django.conf import settings
from django.templatetags.static import static

from .utils import absolute_url, is_local, is_production, is_staging, is_testing


def environment(request):
    return {
        "is_local": is_local(),
        "is_production": is_production(),
        "is_staging": is_staging(),
        "is_testing": is_testing(),
    }


def site(request):
    og_image_url = ""
    if settings.OG_IMAGE:
        og_image_url = absolute_url(static(settings.OG_IMAGE), request)

    return {
        "SITE_NAME": settings.SITE_NAME,
        "SITE_TAGLINE": settings.SITE_TAGLINE,
        "PAGE_URL": absolute_url(request.path, request),
        "OG_IMAGE_URL": og_image_url,
    }
