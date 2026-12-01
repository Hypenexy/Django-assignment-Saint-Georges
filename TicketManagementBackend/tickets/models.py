from django.db import models
from accounts.models import User
from sprints.models import Sprint
from django.db.models import Q, F
# Create your models here.
class Tickets(models.Model):
    '''
    A model to capture all of the properties of a ticket
    Fields:
      title (str): Short summary of the task
      description (str): Longer description of the work, may be empty
      assignee (User|None): User responsible for the ticket
      creator (User): User who created the ticket, set automatically and never by the client
      estimation (int): Estimated time in hours to complete the ticket
      priroity (str): Priority of the ticket can be 3 values low, medium, high
      sprint (Sprint): Sprint the ticket belongs to
      created_at (DateTime): Date and time when the ticket was created
      updated_at (DateTime): Date and time when the ticket was last updated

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
        '''
        Meta class that adds the constraint to check if the estimation value is positive,
        to prevent cases where values are added without going through Django's orm
        '''
        constraints = [
            models.CheckConstraint(condition=Q(estimation__gt = 0),
                                    name = 'ticket_estimation_non_negative',
                                      violation_error_message= 'Estimation must be non negative')
        ]

    @property
    def is_backlog(self):
        '''
        A function to check if a sprint is set to none meaning its considered backlog
        Output:
          (boolean): True if its set to None and False otherwise
        '''
        return self.sprint is None