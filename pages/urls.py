# Name: Robert Depweg
# Class: CIS 218
# Date: 2025-9-15

from django.urls import path

# This was the old function-based-view that we are not using anymore
# from .views import home_page_view
from .views import HomePageView, ProjectsPageView, ContactPageView

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("contact.html", ContactPageView.as_view(), name="contact"),
    path("projects.html", ProjectsPageView.as_view(), name="projects"),
]
