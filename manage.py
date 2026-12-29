#!/usr/bin/env python
"""Django's command-line utility for administrative tasks.

The active Theme is chosen only by DJANGO_SETTINGS_MODULE, e.g. themes.drydock.settings.local.
"""

import os
import sys

LOCAL_SUFFIX = ".settings.local"


def use_testing_settings_for_local_tests(argv):
    """`manage.py test` with a Theme's local settings runs under that Theme's testing settings instead."""
    settings_module = os.environ["DJANGO_SETTINGS_MODULE"]
    if argv[1:2] == ["test"] and settings_module.endswith(LOCAL_SUFFIX):
        os.environ["DJANGO_SETTINGS_MODULE"] = (
            settings_module.removesuffix(LOCAL_SUFFIX) + ".settings.testing"
        )


def main():
    if not os.environ.get("DJANGO_SETTINGS_MODULE"):
        sys.exit(
            "DJANGO_SETTINGS_MODULE is not set.\n"
            "Set it to a Theme's settings, e.g.\n"
            "  export DJANGO_SETTINGS_MODULE=themes.drydock.settings.local"
        )
    use_testing_settings_for_local_tests(sys.argv)
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
