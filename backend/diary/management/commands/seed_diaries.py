from datetime import date, timedelta

from django.core.management.base import BaseCommand

from diary.models import DiaryEntry
from diary.embeddings import upsert_diary_vector


class Command(BaseCommand):
    help = "Populate sample diary entries for demonstration purposes"

    def handle(self, *args, **options):
        if DiaryEntry.objects.exists():
            self.stdout.write(self.style.WARNING("Diary entries already exist; skipping seed."))
            return

        sample_entries = [
            {
                "title": "A quiet morning",
                "date": date.today() - timedelta(days=2),
                "content": "I woke up early, took a long walk, and felt calm. The fresh air helped me think clearly about my goals.",
            },
            {
                "title": "Coffee with Rahul",
                "date": date.today() - timedelta(days=5),
                "content": "I met Rahul for coffee after a long time. We talked about building a company together and it made me feel inspired and motivated.",
            },
            {
                "title": "A productive coding sprint",
                "date": date.today() - timedelta(days=8),
                "content": "I spent the afternoon coding and finished a meaningful feature. Finishing something tangible made me feel proud and happy.",
            },
            {
                "title": "Late evening reflection",
                "date": date.today() - timedelta(days=12),
                "content": "I wrote down my worries and reflected on the week. It helped me settle down and think about what matters most.",
            },
        ]

        for item in sample_entries:
            entry = DiaryEntry.objects.create(**item)
            try:
                metadata = {"diary_id": entry.id, "date": str(entry.date), "title": entry.title}
                upsert_diary_vector(entry.id, f"{entry.title}\n{entry.content}", metadata)
            except Exception:
                # don't fail the seed if embedding service is unavailable
                pass

        self.stdout.write(self.style.SUCCESS(f"Created {len(sample_entries)} sample diary entries."))
