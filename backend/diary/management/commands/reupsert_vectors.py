from django.core.management.base import BaseCommand

from diary.models import DiaryEntry


class Command(BaseCommand):
    help = "Re-upsert embeddings for all DiaryEntry rows into Chroma"

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Don't call the embedding service; just report how many entries would be upserted",
        )

    def handle(self, *args, **options):
        dry_run = options.get("dry_run", False)
        entries = DiaryEntry.objects.all()
        total = entries.count()
        if total == 0:
            self.stdout.write(self.style.WARNING("No diary entries found. Nothing to upsert."))
            return

        self.stdout.write(f"Found {total} diary entries. {'(dry-run)' if dry_run else ''}")

        success = 0
        failed = 0

        # Defer importing the embeddings helper so we can provide a clearer error
        # message if Chroma or the embedding model isn't available.
        try:
            from diary.embeddings import upsert_diary_vector
        except Exception as e:
            self.stderr.write(self.style.ERROR(f"Could not initialize embedding client: {e}"))
            self.stderr.write(self.style.WARNING("Make sure the Chroma server is running (docker compose up -d chroma) and the embedding dependencies are installed."))
            return

        for entry in entries:
            try:
                if dry_run:
                    self.stdout.write(f"[dry] Would upsert id={entry.id} title={entry.title}")
                else:
                    metadata = {"diary_id": entry.id, "date": str(entry.date), "title": entry.title}
                    upsert_diary_vector(entry.id, f"{entry.title}\n{entry.content}", metadata)
                    success += 1
            except Exception as e:
                failed += 1
                self.stderr.write(f"Failed to upsert id={entry.id}: {e}")

        if dry_run:
            self.stdout.write(self.style.SUCCESS(f"Dry run complete. {total} entries would be upserted."))
        else:
            self.stdout.write(self.style.SUCCESS(f"Upsert complete. Success={success} Failed={failed}"))
