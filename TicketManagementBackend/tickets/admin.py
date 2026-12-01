from django.contrib import admin
from .models import Tickets
# Register your models here.

@admin.register(Tickets)
class TicketAdminModel(admin.ModelAdmin):
    fields = ['title', 'description', 'assignee','estimation', 'priority', 'sprint']
    list_display = ('id', 'title', 'description','creator','assignee')
