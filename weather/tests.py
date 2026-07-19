from django.test import TestCase, Client
from django.urls import reverse

class WeatherAppTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.index_url = reverse('index')

    def test_index_view_status_code_and_template(self):
        """Verify the landing page loads successfully and uses the index template."""
        response = self.client.get(self.index_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'weather/index.html')
        self.assertContains(response, 'Welcome to SkyCast')
        self.assertNotContains(response, 'Humidity')  # Weather details shouldn't display yet

    def test_empty_city_search_handling(self):
        """Verify a search with an empty city query is handled gracefully."""
        response = self.client.get(self.index_url, {'city': '   '})
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'weather/index.html')
        # Empty input should not trigger weather API search error flags by default
        self.assertContains(response, 'Welcome to SkyCast')
