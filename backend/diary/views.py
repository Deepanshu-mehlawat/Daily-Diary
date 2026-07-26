import json

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from .models import DiaryEntry
from .embeddings import upsert_diary_vector


def _read_json_body(request):
    if request.content_type and "application/json" in request.content_type:
        try:
            return json.loads(request.body.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            return {}
    return {}


@csrf_exempt
@require_http_methods(["GET", "POST"])
def diary_list(request):
    if request.method == "POST":
        payload = _read_json_body(request)
        title = payload.get("title", "Untitled")
        date = payload.get("date")
        content = payload.get("content", "")
        if not date:
            return JsonResponse({"error": "date is required"}, status=400)
        entry = DiaryEntry.objects.create(title=title, date=date, content=content)
        # create an embedding and upsert into Chroma
        try:
            metadata = {"diary_id": entry.id, "date": str(entry.date), "title": entry.title}
            upsert_diary_vector(entry.id, f"{entry.title}\n{entry.content}", metadata)
        except Exception:
            # fail silently for now -- embedding service may be offline
            pass
        return JsonResponse({"id": entry.id, "title": entry.title, "date": str(entry.date), "content": entry.content})

    entries = DiaryEntry.objects.order_by("-date")
    payload = [{"id": entry.id, "title": entry.title, "date": str(entry.date), "content": entry.content} for entry in entries]
    return JsonResponse(payload, safe=False)
