from django.shortcuts import render
from blog.models import Post, Category,Comment
from blog.form import CommentForm
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

# Create your views here.
def blog(request, author=None,cat_name=None,tag_name=None):
    posts = Post.objects.filter(status=True)
    if author!=None:
         posts = Post.objects.filter(status=1)
         posts = Post.objects.filter(author__username=author,status=1)   
    if cat_name!=None:
         posts = Post.objects.filter(status=1)
         posts = Post.objects.filter(category__name=cat_name,status=1)
    if tag_name!=None:
         posts = Post.objects.filter(status=1)
         posts = Post.objects.filter(tags__name=tag_name,status=1)
    posts = Paginator(posts, 4)
    try:
         page_number=request.GET.get('page')
         posts=posts.get_page(page_number)
    except EmptyPage:
         posts=posts.get_page(1)
    except PageNotAnInteger:
         posts=posts.get_page(1)
    context={'posts':posts}
    return render(request, 'blog/blog.html', context)

def post(request, post_id):
    if request.method == 'POST':
         form=CommentForm(request.POST)
         if form.is_valid():
             form.save()
             messages.add_message(request, messages.SUCCESS, 'Your comment has been sent')
         else:
             messages.add_message(request, messages.ERROR, 'Your comment has not been sent')
    post = Post.objects.get(id=post_id)
    comments=Comment.objects.filter(post=post.id,approved=True)
    context={'post':post,'comments':comments,}
    return render(request, 'blog/post.html', context)
def search(request):
     posts = Post.objects.filter(status=True)
     if request.method=='GET':
          posts=posts.filter(title__contains=request.GET['s'])
     context={'posts':posts}
     return render(request, 'blog/blog.html', context)