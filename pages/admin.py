from django.contrib import admin
from pages.models import Qoute
# Register your models here.
class QouteaAdmin(admin.ModelAdmin):
   list_display = ('name','email','service')
   list_filter = ('name','email','service')
   search_fields = ('name','email','service')   

admin.site.register(Qoute,QouteaAdmin)