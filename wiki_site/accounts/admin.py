from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_superuser')
    actions = ['delete_selected_users']
    
    def delete_selected_users(self, request, queryset):
        if request.user in queryset:
            self.message_user(request, "You cannot delete yourself!", level='error')
            return
        for user in queryset:
            user.delete()
        self.message_user(request, f"Deleted {queryset.count()} users")
    
    delete_selected_users.short_description = "Delete selected users"

admin.site.register(CustomUser, CustomUserAdmin)