from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


# Register your models here.
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('email', 'is_staff', 'is_superuser', 'is_active', 'is_verify')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'is_verify')
    search_fields = ('email',)
    ordering = ('created_at', 'updated_at')

    fieldsets = (
        ('Authentications', {'fields': ('email', 'password')}),
        ('Permissions', {'fields': ('is_staff', 'is_superuser', 'is_active', 'is_verify')}),
        ('Groups', {'fields': ('groups', 'user_permissions')}),
    )

    add_fieldsets = (
        ('Create User', {'fields': ('email', 'password1', 'password2')}),
        ('Permissions', {'fields': ('is_staff', 'is_superuser', 'is_active', 'is_verify')}),
        ('Groups', {'fields': ('groups', 'user_permissions')}),
    )


admin.site.register(User, CustomUserAdmin)
