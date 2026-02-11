from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, Wishlist
from products.models import Laptop


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""

    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True, max_length=150)
    password = serializers.CharField(write_only=True, required=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'confirm_password']
        read_only_fields = ['id']

    def validate(self, data):
        """Validate that passwords match."""
        if data.get('password') != data.get('confirm_password'):
            raise serializers.ValidationError({'confirm_password': 'Passwords do not match.'})
        return data

    def validate_email(self, value):
        """Validate that email is unique."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Email already registered.')
        return value

    def validate_username(self, value):
        """Validate that username is unique."""
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('Username already taken.')
        return value

    def create(self, validated_data):
        """Create and save user."""
        validated_data.pop('confirm_password')
        user = User.objects.create_user(**validated_data)
        return user



class UserLoginSerializer(serializers.Serializer):
    """
    Serializer for user login.
    Example:
        POST /api/v1/auth/login/
        {
            "email": "user@example.com",
            "password": "yourpassword"
        }
    """
    email = serializers.EmailField(required=True)
    password = serializers.CharField(required=True, write_only=True, trim_whitespace=False)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')
        if email and password:
            user = authenticate(request=self.context.get('request'), username=email, password=password)
            if not user:
                raise serializers.ValidationError({'detail': 'Invalid email or password.'}, code='authorization')
            if not user.is_active:
                raise serializers.ValidationError({'detail': 'User account is disabled.'}, code='authorization')
            data['user'] = user
            return data
        raise serializers.ValidationError({'detail': 'Email and password are required.'}, code='authorization')


class UserLoginResponseSerializer(serializers.ModelSerializer):
    """Serializer for login response."""

    access = serializers.SerializerMethodField()
    refresh = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'access', 'refresh']

    def get_access(self, obj):
        """Generate access token."""
        refresh = RefreshToken.for_user(obj)
        return str(refresh.access_token)

    def get_refresh(self, obj):
        """Generate refresh token."""
        refresh = RefreshToken.for_user(obj)
        return str(refresh)



class UserProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for user profile.
    Example:
        GET /api/v1/user/profile/
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'joined_at']
        read_only_fields = ['id', 'email', 'joined_at']



class UserProfileUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating user profile (username only).
    Example:
        PUT /api/v1/user/profile/
        {
            "username": "new_username"
        }
    """
    class Meta:
        model = User
        fields = ['username']

    def validate_username(self, value):
        user = self.context['request'].user
        if User.objects.filter(username=value).exclude(id=user.id).exists():
            raise serializers.ValidationError('Username already taken.')
        return value

class LogoutSerializer(serializers.Serializer):
    """
    Serializer for logout (blacklist refresh token).
    Example:
        POST /api/v1/auth/logout/
        {
            "refresh": "<refresh_token>"
        }
    """
    refresh = serializers.CharField()


class WishlistSerializer(serializers.ModelSerializer):
    """Serializer for wishlist items."""

    product_details = serializers.SerializerMethodField()

    class Meta:
        model = Wishlist
        fields = ['id', 'product_id', 'product_details', 'created_at']
        read_only_fields = ['id', 'created_at']

    def get_product_details(self, obj):
        """Fetch product details from Product model."""
        try:
            product = Laptop.objects.get(id=obj.product_id)
            # Get the primary image if available
            image_url = None
            if product.images.exists():
                image_url = product.images.first().image.url
            # Get price from affiliate links
            price = None
            if product.affiliate_links.exists():
                price = float(product.affiliate_links.first().price) if product.affiliate_links.first().price else None
            return {
                'id': product.id,
                'name': product.name,
                'brand': product.brand,
                'price': price,
                'image': image_url,
                'rating': float(product.rating) if product.rating else None,
            }
        except Laptop.DoesNotExist:
            return None


class WishlistCreateSerializer(serializers.ModelSerializer):
    """Serializer for adding items to wishlist."""

    class Meta:
        model = Wishlist
        fields = ['product_id']

    def validate_product_id(self, value):
        """Validate that product exists."""
        if not Laptop.objects.filter(id=value).exists():
            raise serializers.ValidationError('Product does not exist.')
        return value

    def create(self, validated_data):
        """Create wishlist item."""
        user = self.context['request'].user
        product_id = validated_data['product_id']

        # Check for duplicates
        if Wishlist.objects.filter(user=user, product_id=product_id).exists():
            raise serializers.ValidationError('Product already in wishlist.')

        return Wishlist.objects.create(user=user, **validated_data)
