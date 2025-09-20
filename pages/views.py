# Name: Robert Depweg
# Class: CIS 218
# Date: 2025-9-15

from django.views.generic import TemplateView

# This below import is for Function-based-views
# from django.http import HttpResponse


# This is how a function-based view works.
# We will not be doing those in this class/
# But at least you have this that you can reference if need be.
# def home_page_view(request):
#     """Basic Home Page View"""
#     return HttpResponse("Hello, World!")


class HomePageView(TemplateView):
    """Home Page View"""

    template_name = "home.html"

class ProjectsPageView(TemplateView):
    """Projects Page View"""

    template_name = "projects.html"

class ContactPageView(TemplateView):
    """Contact Page View"""

    template_name = "contact.html"
