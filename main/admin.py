from django.contrib import admin
from .models import House  # Import House

@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'price', 'is_available', 'created_at')
    list_filter = ('location', 'is_available')
    search_fields = ('title', 'location')