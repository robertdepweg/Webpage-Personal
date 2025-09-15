# Name: Robert Depweg
# Class: CIS 218
# Date: 2025-9-15

from django.urls import path

# This was the old function-based-view that we are not using anymore
# from .views import home_page_view
from .views import HomePageView, AboutPageView

urlpatterns = [
    path("about/", AboutPageView.as_view(), name="about"),
    path("", HomePageView.as_view(), name="home"),
]
