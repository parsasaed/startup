from django.contrib import admin
from websit.models import Contact, Clients_Say,stuff, Startup

# Register your models here.
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'message')
    list_filter = ('name', 'email', 'subject')
    search_fields = ('name', 'email', 'subject', 'message')
class Clients_SayAdmin(admin.ModelAdmin):
    list_display = ('name', 'profession', 'message')
    list_filter = ('name', 'profession')
    search_fields = ('name', 'profession', 'message')

class stuffAdmin(admin.ModelAdmin):
    list_display = ('name', 'profession', 'active')
    list_filter = ('name', 'profession', 'active')
    search_fields = ('name', 'profession')
class startupAdmin(admin.ModelAdmin):
    list_display=['email']

admin.site.register(Startup, startupAdmin)
admin.site.register(stuff, stuffAdmin)
admin.site.register(Clients_Say, Clients_SayAdmin)    
admin.site.register(Contact, ContactAdmin)