from django.urls import path
from websit.views import *
app_name = 'websit'
urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('services/', services, name='services'),
    path('satartup/',  satartup, name='satartup'),
]