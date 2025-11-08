from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin
from blog.models import Post, Category, Comment

# Register your models here.
class PostAdmin(SummernoteModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'author')
    list_filter = ('author', 'created_at')
    date_hierarchy = 'created_at'
    empty_value_display = '-empty-'
    summer_note_fields=('content',) 

class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'name', 'email', 'website',  'created_at')
    search_fields = ('post', 'name', 'email')
    list_filter = ('post', 'name', 'approved')
    date_hierarchy = 'created_at'
    empty_value_display = '-empty-'

admin.site.register(Post, PostAdmin)
admin.site.register(Category)
admin.site.register(Comment, CommentAdmin)