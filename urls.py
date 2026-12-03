from django.urls import path
from . import views

urlpatterns = [
    path("", views.resume_builder, name="resume_builder"),
    path("<int:pk>/", views.resume_preview, name="resume_preview"),
]