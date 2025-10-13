"""
URL patterns for Echo Plugin API endpoints
"""

from django.urls import path

from . import views

urlpatterns = [
    path("echo/", views.EchoView.as_view(), name="echo"),
    path("status/", views.StatusView.as_view(), name="status"),
    path("test/", views.TestView.as_view(), name="test"),  # For authentication-free testing
]
