from datetime import date

from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from accounts.models import User
from tickets.models import Tickets

from .models import Sprint


class SprintAPITests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username="admin", password="test-password", role="admin"
        )
        self.employee = User.objects.create_user(
            username="employee", password="test-password", role="employee"
        )

    def authenticate_as(self, user):
        token, _ = Token.objects.get_or_create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

    def sprint_payload(self, **overrides):
        payload = {
            "name": "Sprint 1",
            "description": "",
            "start_date": "2026-01-01",
            "end_date": "2026-01-14",
        }
        payload.update(overrides)
        return payload

    def test_admin_creates_sprint_with_server_managed_fields(self):
        self.authenticate_as(self.admin)
        response = self.client.post(
            "/sprints/",
            self.sprint_payload(created_by=self.employee.pk, status=Sprint.CLOSED),
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        sprint = Sprint.objects.get(pk=response.data["id"])
        self.assertEqual(sprint.created_by, self.admin)
        self.assertEqual(sprint.status, Sprint.ACTIVE)

    def test_employees_can_read_but_cannot_mutate_or_close_sprints(self):
        sprint = Sprint.objects.create(
            name="Sprint 1",
            start_date=date(2026, 1, 1),
            end_date=date(2026, 1, 14),
            created_by=self.admin,
        )
        self.authenticate_as(self.employee)

        self.assertEqual(self.client.get("/sprints/").status_code, 200)
        self.assertEqual(
            self.client.get(f"/sprints/{sprint.pk}/").status_code, 200
        )
        self.assertEqual(
            self.client.post("/sprints/", self.sprint_payload(), format="json").status_code,
            403,
        )
        self.assertEqual(
            self.client.patch(
                f"/sprints/{sprint.pk}/", {"name": "Changed"}, format="json"
            ).status_code,
            403,
        )
        self.assertEqual(self.client.delete(f"/sprints/{sprint.pk}/").status_code, 403)
        self.assertEqual(
            self.client.post(f"/sprints/{sprint.pk}/close/").status_code, 403
        )

    def test_invalid_date_range_is_rejected(self):
        self.authenticate_as(self.admin)
        response = self.client.post(
            "/sprints/",
            self.sprint_payload(start_date="2026-01-15", end_date="2026-01-14"),
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("end_date", response.data)

    def test_sprint_collection_is_paginated(self):
        for index in range(3):
            Sprint.objects.create(
                name=f"Sprint {index}",
                start_date=date(2026, 1, 1),
                end_date=date(2026, 1, 14),
                created_by=self.admin,
            )
        self.authenticate_as(self.employee)

        response = self.client.get("/sprints/?page_size=2")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 3)
        self.assertEqual(len(response.data["results"]), 2)
        self.assertIsNotNone(response.data["next"])

    def test_admin_can_close_sprint_and_it_remains_retrievable(self):
        sprint = Sprint.objects.create(
            name="Sprint 1",
            start_date=date(2026, 1, 1),
            end_date=date(2026, 1, 14),
            created_by=self.admin,
        )
        self.authenticate_as(self.admin)

        response = self.client.post(f"/sprints/{sprint.pk}/close/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["status"], Sprint.CLOSED)
        self.assertEqual(self.client.get(f"/sprints/{sprint.pk}/").status_code, 200)

    def test_delete_moves_associated_tickets_to_backlog(self):
        sprint = Sprint.objects.create(
            name="Sprint 1",
            start_date=date(2026, 1, 1),
            end_date=date(2026, 1, 14),
            created_by=self.admin,
        )
        ticket = Tickets.objects.create(
            title="Ticket",
            creator=self.admin,
            estimation=1,
            sprint=sprint,
        )
        self.authenticate_as(self.admin)

        response = self.client.delete(f"/sprints/{sprint.pk}/")

        self.assertEqual(response.status_code, 204)
        ticket.refresh_from_db()
        self.assertIsNone(ticket.sprint)

    def test_cannot_assign_ticket_to_closed_sprint(self):
        sprint = Sprint.objects.create(
            name="Sprint 1",
            start_date=date(2026, 1, 1),
            end_date=date(2026, 1, 14),
            status=Sprint.CLOSED,
            created_by=self.admin,
        )
        self.authenticate_as(self.admin)

        response = self.client.post(
            "/tickets/create_ticket/",
            {"title": "Ticket", "estimation": 1, "sprint": sprint.pk},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("sprint", response.data)
