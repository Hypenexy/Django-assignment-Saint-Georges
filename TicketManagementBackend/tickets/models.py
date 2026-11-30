from django.db import models
from accounts.models import User
from sprints.models import Sprint
from django.db.models import Q, F
# Create your models here.
class Tickets(models.Model):
    '''
    A model to capture all of the properties of a ticket
    Fields:
      title: a char field with max length of 50 that cant be null or blank
    '''
    title = models.CharField(max_length=50, null = False, blank = False)
    description = models.TextField(blank=True)
    assignee = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='assigned_tickets', null=True)
    creator = models.ForeignKey(User, on_delete=models.PROTECT, null=False, related_name='created_tickets')
    estimation = models.PositiveIntegerField(default = 0)
    priority = models.CharField(max_length=20, choices = [('low', 'Low'),('medium', 'Medium'),('high', 'High')], default = 'medium')
    sprint = models.ForeignKey(Sprint, on_delete = models.SET_NULL, related_name='tickets', null = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)    

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(estimation__gt = 0),
                                    name = 'ticket_estimation_non_negative',
                                      violation_error_message= 'Estimation must be non negative')
        ]

    @property
    def is_backlog(self):
        return self.sprint is None