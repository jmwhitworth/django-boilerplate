from .utils import is_production


def noindex_outside_production(get_response):
    """Keeps staging and local copies of the site out of search results."""

    def middleware(request):
        response = get_response(request)
        if not is_production():
            response["X-Robots-Tag"] = "noindex, nofollow"
        return response

    return middleware
