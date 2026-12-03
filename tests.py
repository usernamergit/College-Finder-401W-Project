from urllib.parse import parse_qs, urlsplit

from django.test import SimpleTestCase
from django.urls import reverse


class JobSearchTests(SimpleTestCase):
    def test_search_filters_are_included_in_each_job_site_link(self):
        response = self.client.get(
            reverse("job_search"),
            {
                "q": "data analyst",
                "location": "Providence, RI",
                "type": "full-time",
                "workplace": "remote",
                "experience": "entry-level",
                "salary": "80000",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["sources"]), 6)

        indeed = next(
            source for source in response.context["sources"]
            if source["name"] == "Indeed"
        )
        indeed_query = parse_qs(urlsplit(indeed["search_url"]).query)
        self.assertEqual(indeed_query["l"], ["Providence, RI"])
        self.assertIn("data analyst", indeed_query["q"][0])
        self.assertIn("Full-time", indeed_query["q"][0])
        self.assertIn("Remote", indeed_query["q"][0])
        self.assertIn("$80000+", indeed_query["q"][0])

        google = next(
            source for source in response.context["sources"]
            if source["name"] == "Google Jobs"
        )
        google_query = parse_qs(urlsplit(google["search_url"]).query)
        self.assertEqual(google_query["ibp"], ["htl;jobs"])
        self.assertIn("Providence, RI", google_query["q"][0])

    def test_invalid_filters_and_salary_are_ignored(self):
        response = self.client.get(
            reverse("job_search"),
            {
                "q": "nurse",
                "type": "made-up",
                "workplace": "somewhere",
                "experience": "unknown",
                "salary": "not-a-number",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["job_type"], "")
        self.assertEqual(response.context["workplace"], "")
        self.assertEqual(response.context["experience"], "")
        self.assertEqual(response.context["minimum_salary"], "")
        self.assertEqual(response.context["search_location"], "New England")

    def test_empty_search_defaults_to_new_england(self):
        response = self.client.get(reverse("job_search"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["location"], "New England")
        self.assertEqual(response.context["search_query"], "jobs")
