from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    class Meta:
        permissions = [
            ("can_manage_users", "Can add, edit, and delete users"),
            ("can_manage_content", "Can manage all content"),
        ]
    
    def can_edit_article(self, article):
        """All users can edit any article"""
        return True
    
    def can_delete_article(self, article):
        """Only author or admin can delete"""
        return self.is_superuser or article.author == self