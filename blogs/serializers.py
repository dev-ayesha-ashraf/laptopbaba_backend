from rest_framework import serializers
from .models import Category, BlogPost, BlogSection, BlogGallery

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']

class BlogSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogSection
        fields = ['id', 'heading', 'text', 'image', 'order']

class BlogGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogGallery
        fields = ['id', 'image', 'caption', 'order']

class BlogPostSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField()
    sections = BlogSectionSerializer(many=True, read_only=True)
    gallery_images = BlogGallerySerializer(many=True, read_only=True)

    class Meta:
        model = BlogPost
        fields = [
            'id', 'title', 'author', 'published_on', 'category', 'highlights',
            'cover_image', 'content', 'slug', 'created_at', 'updated_at',
            'sections', 'gallery_images'
        ]
