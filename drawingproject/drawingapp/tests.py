from django.test import TestCase
from django.urls import reverse


class DrawingPageTests(TestCase):
    def test_index_page_displays_drawing_tools(self):
        response = self.client.get(reverse('drawingapp:index'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<canvas')
        self.assertContains(response, 'Rectangle')
        self.assertContains(response, 'Circle')
