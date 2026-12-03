from django.test import SimpleTestCase
from django.urls import reverse


class TemporaryResumeBuilderTests(SimpleTestCase):
    def test_builder_page_loads(self):
        response = self.client.get(reverse('resume_builder'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Temporary Resume Builder')

    def test_post_displays_preview_with_split_skills_and_accomplishments(self):
        response = self.client.post(reverse('resume_builder'), {
            'full_name': 'Alex Example',
            'email': 'alex@example.com',
            'phone': '555-0100',
            'summary': 'A short profile.',
            'education_school': 'New England College',
            'education_credential': 'B.A.',
            'education_years': '2022-2026',
            'experience_role': 'Student Assistant',
            'experience_organization': 'Campus Library',
            'experience_bullets': 'Helped students\nOrganized materials',
            'skills': 'Research, Writing',
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Alex Example')
        self.assertContains(response, '<li>Research</li>', html=True)
        self.assertContains(response, '<li>Writing</li>', html=True)
        self.assertContains(response, '<li>Helped students</li>', html=True)
        self.assertContains(response, 'Print resume')
