from datetime import date

from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from accounts.models import User
from sprints.models import Sprint

from .models import Tickets


class TicketFilterTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username="admin", password="test-password", role="admin"
        )
        self.alice = User.objects.create_user(
            username="alice", password="test-password", role="employee"
        )
        self.bob = User.objects.create_user(
            username="bob", password="test-password", role="employee"
        )
        self.sprint_one = Sprint.objects.create(
            name="Sprint 1",
            start_date=date(2026, 1, 1),
            end_date=date(2026, 1, 14),
            created_by=self.admin,
        )
        self.sprint_two = Sprint.objects.create(
            name="Sprint 2",
            start_date=date(2026, 1, 15),
            end_date=date(2026, 1, 28),
            created_by=self.admin,
        )
        self.matching_ticket = Tickets.objects.create(
            title="Matching ticket",
            creator=self.admin,
            assignee=self.alice,
            estimation=1,
            priority="high",
            sprint=self.sprint_one,
        )
        Tickets.objects.create(
            title="Different sprint",
            creator=self.admin,
            assignee=self.alice,
            estimation=1,
            priority="high",
            sprint=self.sprint_two,
        )
        Tickets.objects.create(
            title="Different priority and assignee",
            creator=self.admin,
            assignee=self.bob,
            estimation=1,
            priority="low",
            sprint=self.sprint_one,
        )

    def authenticate_as(self, user):
        token, _ = Token.objects.get_or_create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

    def test_from_user_filters_by_priority_assignee_and_sprint(self):
        self.authenticate_as(self.admin)

        response = self.client.get(
            f"/tickets/from_user/{self.admin.pk}/",
            {
                "priority": "high",
                "assignee": self.alice.pk,
                "sprint": self.sprint_one.pk,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [ticket["title"] for ticket in response.data],
            [self.matching_ticket.title],
        )

    def test_assigned_to_me_can_filter_by_sprint(self):
        self.authenticate_as(self.alice)

        response = self.client.get(
            "/tickets/assigned_to_me/",
            {"sprint": self.sprint_two.pk},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [ticket["title"] for ticket in response.data],
            ["Different sprint"],
        )
