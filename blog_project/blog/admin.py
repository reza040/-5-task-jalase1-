from django.contrib import admin
from .models import Author, Tag, Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'status', 'publish_date', 'created_at']
    list_filter = ['status', 'publish_date', 'tags']
    search_fields = ['title', 'content']
    filter_horizontal = ['tags']

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email']
    search_fields = ['first_name', 'last_name']

admin.site.register(Tag)