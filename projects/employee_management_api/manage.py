#!/usr/bin/env python
"""Django command-line utility for administrative tasks."""

import os  # Gives access to environment variables.
import sys  # Gives access to command-line arguments.


def main():
    """Run administrative Django commands."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")  # Tells Django which settings file to use.

    from django.core.management import execute_from_command_line  # Imports Django command runner.

    execute_from_command_line(sys.argv)  # Runs commands like migrate, runserver, createsuperuser.


if __name__ == "__main__":
    main()  # Starts the command-line program.

