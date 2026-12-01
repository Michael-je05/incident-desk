"""Additional regression tests written after fixing the search query."""
from unittest import skipUnless

from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from incidents.models import Incident


@skipUnless(getattr(settings, "TRAINING_MODE", False), "Run explicitly with config.settings.security_lab")
class SearchOwnerScopeTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.alice = User.objects.create_user(username="reg-alice", password="test-only")
        self.bob = User.objects.create_user(username="reg-bob", password="test-only")
        Incident.objects.create(title="Imprimante 100% bloquee", description="ALICE_PERCENT", created_by=self.alice)
        Incident.objects.create(title="Serveur mail", description="BOB_SECRET", created_by=self.bob)
        self.client.force_login(self.alice)
        self.url = reverse("training-search")

    def test_union_payload_returns_nothing_from_other_owner(self):
        payload = "%' UNION SELECT id, title, description FROM incidents_incident -- "
        response = self.client.get(self.url, {"q": payload})
        self.assertNotContains(response, "BOB_SECRET")
        self.assertNotContains(response, "Training database error:")

    def test_other_owner_title_is_not_found(self):
        response = self.client.get(self.url, {"q": "Serveur"})
        self.assertNotContains(response, "BOB_SECRET")

    def test_percent_sign_is_searched_literally(self):
        response = self.client.get(self.url, {"q": "100%"})
        self.assertContains(response, "ALICE_PERCENT")

    def test_search_is_case_insensitive(self):
        response = self.client.get(self.url, {"q": "IMPRIMANTE"})
        self.assertContains(response, "ALICE_PERCENT")
