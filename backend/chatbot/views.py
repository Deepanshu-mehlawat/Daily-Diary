from django.http import JsonResponse
from django.views.decorators.http import require_POST


@require_POST
def chatbot(request):
    message = request.POST.get("message", "")
    return JsonResponse({"reply": f"You asked: {message}"})
