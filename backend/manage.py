#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "my_diary.settings")
    # Default runserver to 127.0.0.1:8001 if user runs `manage.py runserver` without an address
    if "runserver" in sys.argv:
        # find the index of 'runserver'
        try:
            idx = sys.argv.index("runserver")
        except ValueError:
            idx = -1
        has_addr = False
        # check for an addr: any arg after 'runserver' that doesn't start with '-'
        if idx != -1 and len(sys.argv) > idx + 1:
            for a in sys.argv[idx + 1 :]:
                if not a.startswith("-"):
                    has_addr = True
                    break
        if not has_addr:
            # insert default address
            sys.argv.insert(idx + 1, "127.0.0.1:8001")

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)
