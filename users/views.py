from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from .models import User, Wishlist
from .serializers import (
    UserRegistrationSerializer,
    UserLoginSerializer,
    UserLoginResponseSerializer,
    UserProfileSerializer,
    UserProfileUpdateSerializer,
    WishlistSerializer,
    WishlistCreateSerializer,
)


class RegisterView(viewsets.GenericViewSet):
    """ViewSet for user registration."""

    permission_classes = [AllowAny]
    serializer_class = UserRegistrationSerializer

    @action(detail=False, methods=['post'])
    def register(self, request):
        """Register a new user."""
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {
                    'message': 'User registered successfully',
                    'user': {
                        'id': user.id,
                        'username': user.username,
                        'email': user.email,
                    }
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



from .serializers import LogoutSerializer

class LoginView(viewsets.GenericViewSet):
    """
    User Login API
    POST /api/v1/auth/login/
    """
    permission_classes = [AllowAny]
    serializer_class = UserLoginSerializer

    @action(detail=False, methods=['post'], url_path='', url_name='login')
    def login(self, request):
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        response_serializer = UserLoginResponseSerializer(user)
        return Response(response_serializer.data, status=status.HTTP_200_OK)



class LogoutView(viewsets.GenericViewSet):
    """
    User Logout API
    POST /api/v1/auth/logout/
    """
    permission_classes = [IsAuthenticated]
    serializer_class = LogoutSerializer

    @action(detail=False, methods=['post'], url_path='', url_name='logout')
    def logout(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        refresh_token = serializer.validated_data['refresh']
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'message': 'Successfully logged out'}, status=status.HTTP_200_OK)
        except TokenError:
            return Response({'error': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)



class UserProfileViewSet(viewsets.GenericViewSet):
    """
    User Profile API
    GET /api/v1/user/profile/
    PUT /api/v1/user/profile/
    """
    permission_classes = [IsAuthenticated]
    serializer_class = UserProfileSerializer

    @action(detail=False, methods=['get'], url_path='profile', url_name='profile')
    def profile(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=['put'], url_path='profile', url_name='update_profile')
    def update_profile(self, request):
        serializer = UserProfileUpdateSerializer(request.user, data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
            'message': 'Profile updated successfully',
            'user': UserProfileSerializer(request.user).data,
        }, status=status.HTTP_200_OK)


class WishlistViewSet(viewsets.GenericViewSet):
    """ViewSet for wishlist management."""

    permission_classes = [IsAuthenticated]
    serializer_class = WishlistSerializer
    queryset = Wishlist.objects.all()

    def get_queryset(self):
        """Return wishlist items for current user."""
        return Wishlist.objects.filter(user=self.request.user)

    @action(detail=False, methods=['get'])
    def list_wishlist(self, request):
        """Get user's wishlist."""
        wishlist = self.get_queryset()
        serializer = WishlistSerializer(wishlist, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'])
    def add_to_wishlist(self, request):
        """Add product to wishlist."""
        serializer = WishlistCreateSerializer(
            data=request.data, context={'request': request}
        )
        if serializer.is_valid():
            wishlist_item = serializer.save()
            return Response(
                WishlistSerializer(wishlist_item).data,
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['delete'], url_path='remove/(?P<product_id>[0-9]+)')
    def remove_from_wishlist(self, request, product_id=None):
        """Remove product from wishlist."""
        wishlist_item = Wishlist.objects.filter(
            user=request.user, product_id=product_id
        ).first()
        if not wishlist_item:
            return Response(
                {'error': 'Wishlist item not found'},
                status=status.HTTP_404_NOT_FOUND,
            )
        wishlist_item.delete()
        return Response(
            {'message': 'Product removed from wishlist'},
            status=status.HTTP_204_NO_CONTENT,
        )
