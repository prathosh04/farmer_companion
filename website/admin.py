from django.contrib import admin
from .models import UserProfile, ContactMessage

# Register your models here.

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'email', 'phone_number', 'has_smartphone', 'area', 'district', 'state')
    search_fields = ('user__username', 'name', 'email', 'phone_number', 'area', 'district', 'state')
    list_filter = ('state', 'district', 'has_smartphone')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'message')
    search_fields = ('name', 'email', 'message')
    list_filter = ('message',)
