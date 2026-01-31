from django.contrib import admin

from .models import Author, Category, Post

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'timestamp', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    
admin.site.register(Author)
admin.site.register(Category)
admin.site.register(Post, PostAdmin)