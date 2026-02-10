from django.contrib import admin
from .models import Category, BlogPost, BlogSection, BlogGallery

class BlogSectionInline(admin.StackedInline):
	model = BlogSection
	extra = 1
	fields = ('heading', 'text', 'image', 'order')
	ordering = ('order',)

class BlogGalleryInline(admin.StackedInline):
	model = BlogGallery
	extra = 1
	fields = ('image', 'caption', 'order')
	ordering = ('order',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	readonly_fields = ("slug",)
	search_fields = ("name",)
	list_display = ("name", "slug")

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
	list_display = ("title", "author", "category", "published_on")
	search_fields = ("title", "author", "content")
	readonly_fields = ("slug",)
	inlines = [BlogSectionInline, BlogGalleryInline]
