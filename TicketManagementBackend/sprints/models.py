from django.db import models
from accounts.models import User
from django.db.models import Q, F
# Create your models here.
class Sprint(models.Model):
    name = models.CharField(max_length=40,null=False, blank=False)
    description = models.TextField()
    start_date = models.DateField(null=False)
    end_date = models.DateField(null=False)
    status = models.CharField(max_length=20, choices = [('active','Active'), ('closed','Closed'),('upcoming','Upcoming')])
    created_by = models.ForeignKey(User, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(start_date__lt = F('end_date')),
                                   name = "start_date_is_lt_end_date",
                                   violation_error_message="Start date must be before end date")
        ]
