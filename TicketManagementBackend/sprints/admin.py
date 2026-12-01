from django.contrib import admin

from .models import Sprint


@admin.register(Sprint)
class SprintAdmin(admin.ModelAdmin):
    list_display = ("name", "start_date", "end_date", "status", "created_by")
    list_filter = ("status",)
    search_fields = ("name",)
