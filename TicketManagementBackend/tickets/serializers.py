from rest_framework import serializers
from .models import Tickets

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tickets
        fields = ['title', 'description', 'assignee','creator','estimation', 'priority', 'sprint', 'created_at', 'updated_at']
        read_only_fields = ['creator', 'created_at', 'updated_at']
