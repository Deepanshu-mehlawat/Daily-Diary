import json

from django.test import TestCase

from .models import DiaryEntry


class DiaryApiTests(TestCase):
    def test_diary_entry_can_be_created_via_json(self):
        response = self.client.post(
            "/diary/entries/",
            data=json.dumps({"title": "A great day", "date": "2026-07-26", "content": "I felt inspired today."}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(DiaryEntry.objects.count(), 1)
        body = response.json()
        self.assertEqual(body["title"], "A great day")

    def test_chat_uses_recent_diary_context(self):
        DiaryEntry.objects.create(title="Meeting Rahul", date="2026-07-25", content="Today I met Rahul and felt motivated.")

        response = self.client.post(
            "/rag/chat/",
            data=json.dumps({"message": "What made me feel motivated?"}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertIn("motivated", body["answer"].lower())
