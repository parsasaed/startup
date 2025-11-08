from django.urls import path
from blog.views import *
app_name = 'blog'
urlpatterns = [
    path('', blog, name='blog'),
    path('post/<int:post_id>', post, name='post'),
    path('author/<str:author>', blog, name='author'),
    path('category/<str:cat_name>',blog,name='category'),
    path('search/',search,name='search'),
    path('tag/<str:tag_name>',blog,name='tag'),
]