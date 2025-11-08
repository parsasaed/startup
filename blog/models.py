from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from taggit.managers import TaggableManager
# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=250)
    def __str__(self):
        return self.name    
    
class Post(models.Model):
    title = models.CharField(max_length=250)
    author=models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='images/')
    content = models.TextField()
    tags=TaggableManager()
    category=models.ManyToManyField(Category)
    status=models.BooleanField(default=False) 
    approved=models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at=models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return reverse('blog:post',kwargs={'post_id':self.id})
class Comment(models.Model):
    post=models.ForeignKey(Post, on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    email=models.EmailField()
    website=models.CharField(max_length=50)
    message=models.TextField()
    approved=models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email
    class Meta:
        ordering = ['-created_at']
