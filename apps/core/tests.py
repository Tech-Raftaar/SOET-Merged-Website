from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from apps.news_events.models import Event
from apps.people.models import FacultyMember


class SOETWebsiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_initial_data')
        User = get_user_model()
        cls.admin_user = User.objects.create_superuser('testadmin', 'admin@example.com', 'pass12345')

    def test_public_pages_return_200(self):
        routes = [
            reverse('core:home'),
            reverse('core:about'),
            reverse('core:contact'),
            reverse('core:search') + '?q=Exam',
            reverse('academics:index'),
            reverse('people:directory'),
            reverse('news_events:events_list'),
            reverse('news_events:notices_list'),
            reverse('committees:index'),
        ]
        for url in routes:
            with self.subTest(url=url):
                resp = self.client.get(url)
                self.assertEqual(resp.status_code, 200)

    def test_detail_pages_and_filters(self):
        dean = FacultyMember.objects.filter(role_type='dean').first()
        self.assertIsNotNone(dean)
        self.assertEqual(self.client.get(reverse('people:detail', args=[dean.slug])).status_code, 200)

        event = Event.objects.first()
        self.assertIsNotNone(event)
        self.assertEqual(self.client.get(reverse('news_events:event_detail', args=[event.slug])).status_code, 200)

        self.assertEqual(self.client.get(reverse('academics:index') + '?program=btech&semester=1').status_code, 200)
        self.assertEqual(self.client.get(reverse('people:directory') + '?q=Ganesh').status_code, 200)
        self.assertEqual(self.client.get(reverse('news_events:notices_list') + '?category=examination').status_code, 200)
        self.assertEqual(self.client.get(reverse('committees:index') + '?committee=soet-tech-raftaar').status_code, 200)

    def test_unfold_admin_accessible(self):
        self.client.force_login(self.admin_user)
        resp = self.client.get('/admin/')
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Sanskaram University')
