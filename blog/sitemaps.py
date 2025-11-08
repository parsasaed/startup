from django.contrib.sitemaps import Sitemap
from blog.models import Post
from django.urls import reverse

class BlogSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.5

    def items(self):
        return Post.objects.filter(status=1)

    def lastmod(self, obj):
         return obj.published_at   
    def get_absolute_url(self,item):
       	 return reverse('blog:post',kwargs={'post_id':item.id})
				