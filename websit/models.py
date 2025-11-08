from django.db import models

# Create your models here.

class Contact(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    subject = models.CharField(max_length=50)
    message = models.TextField()    
    def __str__(self):
        return self.email
class Clients_Say(models.Model):
    name = models.CharField(max_length=200)
    profession = models.CharField(max_length=250)
    message = models.TextField()
    image = models.ImageField(upload_to='images/')
    def __str__(self):
        return self.name

class stuff(models.Model):
    name = models.CharField(max_length=200)
    profession = models.CharField(max_length=250)
    image = models.ImageField(upload_to='images/')
    instagram_link = models.CharField(max_length=200 , null=True)
    facebook_link = models.CharField(max_length=200, null=True)
    twitter_link = models.CharField(max_length=200, null=True)
    linkedin_link = models.CharField(max_length=200, null=True)
    active = models.BooleanField(default=True)
    def __str__(self):
        return self.name
class Startup(models.Model):
    email = models.EmailField()
    def __str__(self):
        return self.email       