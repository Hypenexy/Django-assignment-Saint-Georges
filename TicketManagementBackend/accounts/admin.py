from django.contrib import admin
from .models import User
# Register your models here.
@admin.register(User)
class AccountAdminModel(admin.ModelAdmin):
    fields = ['username', 'email']