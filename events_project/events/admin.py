from django.contrib import admin
from .models import EventCategory, Organizer, Event, Attendee, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'organizer', 'start_date', 'end_date', 'status']
    list_filter = ['event_type', 'status', 'start_date', 'category']
    search_fields = ['title', 'description', 'location']
    date_hierarchy = 'start_date'

@admin.register(Attendee)
class AttendeeAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone']
    search_fields = ['first_name', 'last_name', 'email']

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['attendee', 'event', 'registration_date', 'is_confirmed']
    list_filter = ['is_confirmed', 'registration_date']
    search_fields = ['attendee__first_name', 'attendee__last_name', 'event__title']

admin.site.register(EventCategory)
admin.site.register(Organizer)