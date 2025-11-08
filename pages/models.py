from django.db import models

# Create your models here.
service_choice=[
    ('web development','web development'),
    ('python','python'),
    ('java','java'),
    ]
class Qoute(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    service=models.CharField(max_length=50,choices=service_choice)
    message=models.TextField()  

    def __str__(self):
        return self.name