from django import template
from blog.models import Category, Post

register = template.Library()

@register.inclusion_tag('blog/category.html')
def category():
    categories = Category.objects.all()
    return {'categories':categories}
@register.inclusion_tag('blog/recent-post.html')
def recent_post():
    posts = Post.objects.filter(status=True)[:4]
    return {'posts':posts}