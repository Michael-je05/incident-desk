"""Least-privilege checks: a reporter cannot delete, an incident administrator can."""
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from incidents.models import Incident
from incidents.roles import ADMIN_GROUP_NAME


class RoleSeparationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.reporter = User.objects.create_user(username="role-reporter", password="test-password-only")
        cls.other = User.objects.create_user(username="role-other", password="test-password-only")
        cls.manager = User.objects.create_user(username="role-manager", password="test-password-only")
        group, _ = Group.objects.get_or_create(name=ADMIN_GROUP_NAME)
        cls.manager.groups.add(group)
        cls.own = Incident.objects.create(title="Own report", description="Reporter synthetic record.", created_by=cls.reporter)
        cls.foreign = Incident.objects.create(title="Other report", description="Other synthetic record.", created_by=cls.other)

    def test_reporter_cannot_open_delete_page_even_for_own_incident(self):
        self.client.force_login(self.reporter)
        response = self.client.get(reverse("incidents:delete", args=[self.own.pk]))
        self.assertEqual(response.status_code, 403)

    def test_reporter_post_delete_is_refused_and_record_kept(self):
        self.client.force_login(self.reporter)
        response = self.client.post(reverse("incidents:delete", args=[self.own.pk]))
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Incident.objects.filter(pk=self.own.pk).exists())

    def test_reporter_list_shows_only_own_records(self):
        self.client.force_login(self.reporter)
        response = self.client.get(reverse("incidents:list"))
        self.assertContains(response, "Own report")
        self.assertNotContains(response, "Other report")

    def test_incident_administrator_sees_all_records(self):
        self.client.force_login(self.manager)
        response = self.client.get(reverse("incidents:list"))
        self.assertContains(response, "Own report")
        self.assertContains(response, "Other report")

    def test_incident_administrator_can_delete(self):
        self.client.force_login(self.manager)
        response = self.client.post(reverse("incidents:delete", args=[self.foreign.pk]))
        self.assertRedirects(response, reverse("incidents:list"))
        self.assertFalse(Incident.objects.filter(pk=self.foreign.pk).exists())

    def test_incident_administrator_is_not_django_staff(self):
        self.client.force_login(self.manager)
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 302)
