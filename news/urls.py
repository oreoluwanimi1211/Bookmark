from django.urls import path
from . import views


urlpatterns = [
    path("all/", views.CreateAPIView.as_view(), name="create-news"),
    path("<slug:slug>/", views.RetrieveAPIView.as_view(), name="retrieve-news"),
]