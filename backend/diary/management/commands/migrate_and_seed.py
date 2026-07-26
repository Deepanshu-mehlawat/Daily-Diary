from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = "Run migrations and then seed the database with sample diary entries"

    def add_arguments(self, parser):
        parser.add_argument(
            "--noinput",
            action="store_true",
            help="Do not prompt for input during migrate",
        )

    def handle(self, *args, **options):
        noinput = options.get("noinput", False)

        self.stdout.write(self.style.MIGRATE_HEADING("Applying migrations..."))
        try:
            call_command("migrate", interactive=(not noinput))
        except Exception as e:
            self.stderr.write(self.style.ERROR(f"Migrate failed: {e}"))
            return

        self.stdout.write(self.style.SUCCESS("Migrations applied."))

        self.stdout.write(self.style.MIGRATE_HEADING("Seeding diary entries..."))
        try:
            call_command("seed_diaries")
        except Exception as e:
            self.stderr.write(self.style.ERROR(f"Seeding failed: {e}"))
            return

        self.stdout.write(self.style.SUCCESS("Migrate and seed complete."))
