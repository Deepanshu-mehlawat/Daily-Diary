from django.urls import path

from .views import diary_list

urlpatterns = [
    path("entries/", diary_list, name="diary_list"),
]
