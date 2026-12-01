from django.db import models
from django.db.models import F, Q

from accounts.models import User


class Sprint(models.Model):
    ACTIVE = "active"
    CLOSED = "closed"
    UPCOMING = "upcoming"

    name = models.CharField(max_length=40)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            (ACTIVE, "Active"),
            (CLOSED, "Closed"),
            (UPCOMING, "Upcoming"),
        ],
        default=ACTIVE,
    )
    created_by = models.ForeignKey(User, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(start_date__lte=F("end_date")),
                name="start_date_is_lt_end_date",
                violation_error_message="End date must be on or after start date",
            )
        ]
