from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
    path("diary/", include("diary.urls")),
    path("rag/", include("rag.urls")),
    path("chatbot/", include("chatbot.urls")),
]
