from django.contrib import admin
from .models import Article
from django.contrib.auth import get_user_model

User = get_user_model()

class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'content')
    list_filter = ('created_at', 'author')
    prepopulated_fields = {'slug': ('title',)}
    
    def delete_queryset(self, request, queryset):
        for obj in queryset:
            if obj.can_delete(request.user):
                obj.delete()

admin.site.register(Article, ArticleAdmin)