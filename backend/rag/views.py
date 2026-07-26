import json

from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from google import genai

from diary.models import DiaryEntry
from diary.embeddings import query_similar


def _read_json_body(request):
    if request.content_type and "application/json" in request.content_type:
        try:
            return json.loads(request.body.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            return {}
    return {}


@csrf_exempt
@require_POST
def chat(request):
    payload = _read_json_body(request)
    message = payload.get("message", "")
    # Use semantic retrieval from Chroma
    try:
        retrieved = query_similar(message, top_k=5)
    except Exception:
        retrieved = []

    context_text = "\n\n".join(
        f"Entry {i+1} ({item['metadata'].get('date','unknown')}): {item['metadata'].get('title','')}\n{item['text']}"
        for i, item in enumerate(retrieved)
    )

    if not settings.GEMINI_API_KEY:
        answer = "Gemini API key is not configured."
        return JsonResponse({"answer": answer, "context": context_text})

    if not retrieved:
        answer = "I couldn't find that in your diary."
        return JsonResponse({"answer": answer, "context": context_text})

    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    prompt = (
        "You are a personal diary assistant. Answer ONLY using the diary entries provided below. "
        "If the answer is not present in the diary, say exactly: 'I couldn't find that in your diary yo.'\n\n"
        f"Diary entries:\n{context_text}\n\nQuestion: {message}"
    )

    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )
        answer = response.text.strip() if getattr(response, "text", None) else "I couldn't find that in your diary."
    except Exception:
        answer = "I couldn't find that in your diary."
        print(f"Question: {message}\nAnswer: {answer}\nContext: {context_text}")

    return JsonResponse({
        "answer": answer,
        "context": context_text,
    })
