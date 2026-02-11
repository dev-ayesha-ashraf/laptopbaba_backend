from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Wishlist


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Admin interface for User model."""

    list_display = ('email', 'username', 'is_active', 'joined_at')
    search_fields = ('email', 'username')
    ordering = ('-joined_at',)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('username', 'first_name', 'last_name')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'joined_at')}),
    )
    readonly_fields = ('joined_at', 'last_login')


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    """Admin interface for Wishlist model."""

    list_display = ('user', 'product_id', 'created_at')
    search_fields = ('user__email', 'product_id')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)
