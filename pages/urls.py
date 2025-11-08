from django.urls import path
from pages.views import *
app_name = 'pages'
urlpatterns = [
    path('feature/', feature, name='feature'),
    path('price/', price, name='price'),
    path('qoute/', qoute, name='qoute'),
]