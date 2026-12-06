from django.contrib import admin
from blog.models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at', 'views_count', 'is_published',)
    list_filter = ('is_published', )
    search_fields = ('title', )
