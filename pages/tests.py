# Name: Robert Depweg
# Class: CIS 218
# Date: 2025-9-15

from django.test import SimpleTestCase
from django.urls import reverse

class HomePageTest(SimpleTestCase):
    """Tests for the home page"""

    def test_url_exists_at_correct_location(self):
        """Test URL exists at correct location"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_url_available_by_name(self):
        """Test URL available by name"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_template_name_correct(self):
        """Test template name correct"""
        response = self.client.get(reverse('home'))
        self.assertTemplateUsed(response, 'home.html')

    def test_template_content(self):
        """Test template content"""
        response = self.client.get(reverse('home'))
        self.assertContains(response, "<h1>Homepage</h1>")

class ContactPageTest(SimpleTestCase):
    """Tests for the contact page"""

    def test_url_exists_at_correct_location(self):
        """Test URL exists at correct location"""
        response = self.client.get('/contact/')
        self.assertEqual(response.status_code, 200)

    def test_url_available_by_name(self):
        """Test URL available by name"""
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)

    def test_template_name_correct(self):
        """Test template name correct"""
        response = self.client.get(reverse('contact'))
        self.assertTemplateUsed(response, 'contact.html')

    def test_template_content(self):
        """Test template content"""
        response = self.client.get(reverse('contact'))
        self.assertContains(response, '<h1>Contact Page</h1>')

class ProjectsPageTest(SimpleTestCase):
    """Tests for the projects page"""

    def test_url_exists_at_correct_location(self):
        """Test URL exists at correct location"""
        response = self.client.get('/projects/')
        self.assertEqual(response.status_code, 200)

    def test_url_available_by_name(self):
        """Test URL available by name"""
        response = self.client.get(reverse('projects'))
        self.assertEqual(response.status_code, 200)

    def test_template_name_correct(self):
        """Test template name correct"""
        response = self.client.get(reverse('projects'))
        self.assertTemplateUsed(response, 'projects.html')

    def test_template_content(self):
        """Test template content"""
        response = self.client.get(reverse('projects'))
        self.assertContains(response, '<h1>Projects Page</h1>')
