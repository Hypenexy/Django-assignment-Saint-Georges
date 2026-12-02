"""Populate the database with demo users, sprints and tickets (development only)."""
from datetime import date, timedelta

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from accounts.models import User
from sprints.models import Sprint
from tickets.models import Tickets

DEMO_PASSWORD = "demo-pass-12345"  # demo data only; the command refuses to run when DEBUG is off


class Command(BaseCommand):
    help = "Create demo users (admin/alice/bob), sprints and tickets. Development only."

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true", help="Run even when DEBUG is off.")

    def handle(self, *args, **options):
        if not settings.DEBUG and not options["force"]:
            raise CommandError("Refusing to seed demo data with DEBUG off (use --force).")

        admin = self._user("admin", "admin", staff=True, superuser=True)
        alice = self._user("alice", "employee")
        bob = self._user("bob", "employee")

        today = date.today()
        done, _ = Sprint.objects.get_or_create(
            name="Sprint 1 (done)",
            defaults=dict(
                start_date=today - timedelta(days=28), end_date=today - timedelta(days=15),
                status=Sprint.CLOSED, created_by=admin,
            ),
        )
        current, _ = Sprint.objects.get_or_create(
            name="Sprint 2 (current)",
            defaults=dict(
                start_date=today - timedelta(days=7), end_date=today + timedelta(days=7),
                created_by=admin, description="Current working sprint",
            ),
        )

        if not Tickets.objects.exists():
            rows = [
                ("Set up CI pipeline", alice, 8, "high", done),
                ("Login page copy", bob, 2, "low", done),
                ("Implement ticket search", alice, 13, "high", current),
                ("Fix pagination bug", bob, 3, "medium", current),
                ("Write onboarding docs", alice, 5, "low", current),
                ("Evaluate caching layer", bob, 8, "medium", None),
                ("Dark mode", alice, 5, "low", None),
                ("Audit log export", bob, 13, "high", None),
            ]
            for title, assignee, est, prio, sprint in rows:
                Tickets.objects.create(
                    title=title, assignee=assignee, estimation=est, priority=prio,
                    sprint=sprint, creator=admin,
                )

        self.stdout.write(self.style.SUCCESS("Demo data ready."))
        self.stdout.write(f"  admin (Admin)    / {DEMO_PASSWORD}   (also a Django Admin superuser)")
        self.stdout.write(f"  alice (Employee) / {DEMO_PASSWORD}")
        self.stdout.write(f"  bob   (Employee) / {DEMO_PASSWORD}")

    def _user(self, username, role, staff=False, superuser=False):
        user, created = User.objects.get_or_create(
            username=username,
            defaults=dict(
                email=f"{username}@example.com", role=role,
                is_staff=staff, is_superuser=superuser,
            ),
        )
        if created:
            user.set_password(DEMO_PASSWORD)
            user.save()
        return user
