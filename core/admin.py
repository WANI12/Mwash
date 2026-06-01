from django.contrib import admin
from .models import Customer, Location, WaterPoint


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'reference', 'active', 'created_at')
    search_fields = ('name', 'reference')
    list_filter = ('active',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'customer', 'active')
    search_fields = ('name', 'customer__name', 'address')
    list_filter = ('active',)


@admin.register(WaterPoint)
class WaterPointAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'status', 'last_reported')
    search_fields = ('name', 'location__name', 'location__customer__name')
    list_filter = ('status',)
