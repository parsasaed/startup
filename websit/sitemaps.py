from django.contrib import sitemaps
from django.urls import reverse


class StaticViewSitemap(sitemaps.Sitemap):
    priority = 0.5
    changefreq = "daily"

    def items(self):
        return ["websit:home", "websit:about", "websit:contact", "websit:services"]

    def location(self, item):
        return reverse(item)
