from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    '''
    Custom user class to capture a users Role as well
    the 2 roles are:
      Admin
      Employee
    The class implements 2 functions is_admin, and is_user
    '''
    role = models.CharField(max_length=20, choices=[('admin', 'Admin'), ('employee', 'Employee')], default = 'employee')

    def is_admin(self):
        '''
        Returns true if the role of the user is set to admin
        Output
          (bool): True if the role is set to admin
        '''
        return self.role == 'admin'

    def is_user(self):
        '''
        Returns true if the role of the user is set to employee
        Output
          (bool): True if the role is set to employee
        '''        
        return self.role == 'employee'