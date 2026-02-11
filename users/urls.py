from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    RegisterView,
    LoginView,
    LogoutView,
    UserProfileViewSet,
    WishlistViewSet,
)

app_name = 'users'

router = DefaultRouter()
router.register(r'auth', RegisterView, basename='auth')
router.register(r'auth', LoginView, basename='login')
router.register(r'auth', LogoutView, basename='logout')
router.register(r'user', UserProfileViewSet, basename='profile')
router.register(r'user', WishlistViewSet, basename='wishlist')

urlpatterns = [
    # JWT token refresh
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
] + router.urls
