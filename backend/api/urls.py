from django.urls import path

urlpatterns = [
    path("health/", lambda request: __import__("django.http").http.HttpResponse("ok")),
]
