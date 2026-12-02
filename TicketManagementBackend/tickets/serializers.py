from rest_framework import serializers
from .models import Tickets
from sprints.models import Sprint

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
        fields = ['id', 'title', 'description', 'assignee','creator','estimation', 'priority', 'sprint', 'created_at', 'updated_at']
        read_only_fields = ['id', 'creator', 'created_at', 'updated_at']

    def validate_sprint(self, sprint):
        if (
            sprint is not None
            and sprint.status == Sprint.CLOSED
            and (self.instance is None or self.instance.sprint_id != sprint.pk)
        ):
            raise serializers.ValidationError(
                "Tickets cannot be assigned to a closed sprint."
            )
        return sprint
    
    def to_internal_value(self, data):
        if 'creator' in data:
            raise serializers.ValidationError({'creator': 'The creator is automatically set and cant be changed ot specified!'})
        return super().to_internal_value(data)