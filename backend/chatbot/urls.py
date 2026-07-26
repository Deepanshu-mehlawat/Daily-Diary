from django.urls import path

from .views import chatbot

urlpatterns = [
    path("message/", chatbot, name="chatbot_message"),
]
