#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""

import os
import sys


def use_testing_settings_for_tests(argv):
    """
    `manage.py test` runs under the Theme's testing settings whichever of its
    settings were chosen, so no test reaches a real environment's bucket.
    """
    settings_module = os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE", "website.settings.production"
    )
    settings_package = settings_module.rpartition(".")[0]
    if argv[1:2] == ["test"] and settings_package.endswith(".settings"):
        os.environ["DJANGO_SETTINGS_MODULE"] = f"{settings_package}.testing"


def main():
    use_testing_settings_for_tests(sys.argv)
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
