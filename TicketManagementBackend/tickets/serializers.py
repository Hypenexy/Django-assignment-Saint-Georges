from rest_framework import serializers
from .models import Tickets

class TicketSerializer(serializers.ModelSerializer):
    '''
    Custom serializer class for the tickets model inheriting the ModelSerializer class.
    '''
    class Meta:
        '''
        Metaclass to set the following settings
          model is Tickets
          the fields are all of the fields of the Ticket model except id
          sets creator created_at, updated_at to be read only to prevent the user
          from editing them.
        '''
        model = Tickets
        fields = ['title', 'description', 'assignee','creator','estimation', 'priority', 'sprint', 'created_at', 'updated_at']
        read_only_fields = ['creator', 'created_at', 'updated_at']