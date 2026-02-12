from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils.translation import gettext_lazy as _

class CustomUserManager(BaseUserManager):
    """Custom manager for User model with username authentication."""

    def create_user(self, username, email=None, password=None, **extra_fields):
        if not username:
            raise ValueError(_('Username is required'))
        email = self.normalize_email(email) if email else None
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        if not extra_fields.get('is_staff'):
            raise ValueError(_('Superuser must have is_staff=True'))
        if not extra_fields.get('is_superuser'):
            raise ValueError(_('Superuser must have is_superuser=True'))
        return self.create_user(username, email, password, **extra_fields)



class User(AbstractUser):
    """Custom User model with username as primary identifier, email unique."""
    username = models.CharField(max_length=150, unique=True, blank=False)
    email = models.EmailField(unique=True, blank=False)
    joined_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)                                                                  

    objects = CustomUserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    class Meta:
        ordering = ['-joined_at']
        verbose_name = _('User')
        verbose_name_plural = _('Users')

    def __str__(self):
        return self.username


class Wishlist(models.Model):
    """Wishlist model to store user's favorite products."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    product_id = models.IntegerField()  # Reference to Product model
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product_id')
        ordering = ['-created_at']
        verbose_name = _('Wishlist Item')
        verbose_name_plural = _('Wishlist Items')

    def __str__(self):
        return f'{self.user.email} - Product {self.product_id}'
