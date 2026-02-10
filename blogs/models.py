from django.db import models
from django.utils.text import slugify

class Category(models.Model):
	name = models.CharField(max_length=50, unique=True)
	slug = models.SlugField(max_length=60, unique=True, blank=True)

	def save(self, *args, **kwargs):
		if not self.slug:
			base_slug = slugify(self.name)
			slug = base_slug
			counter = 1
			while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
				slug = f"{base_slug}-{counter}"
				counter += 1
			self.slug = slug
		super().save(*args, **kwargs)

	def __str__(self):
		return self.name

class BlogPost(models.Model):
	title = models.CharField(max_length=200)
	author = models.CharField(max_length=100)
	published_on = models.DateField()
	category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts')
	highlights = models.TextField()
	cover_image = models.ImageField(upload_to='blog_covers/')
	content = models.TextField()
	slug = models.SlugField(max_length=220, unique=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['-published_on']

	def save(self, *args, **kwargs):
		if not self.slug:
			base_slug = slugify(self.title)
			slug = base_slug
			counter = 1
			while BlogPost.objects.filter(slug=slug).exclude(pk=self.pk).exists():
				slug = f"{base_slug}-{counter}"
				counter += 1
			self.slug = slug
		super().save(*args, **kwargs)

	def __str__(self):
		return self.title

class BlogSection(models.Model):
	post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='sections')
	heading = models.CharField(max_length=200)
	text = models.TextField()
	image = models.ImageField(upload_to='blog_sections/', blank=True, null=True)
	order = models.PositiveIntegerField()

	class Meta:
		ordering = ['order']

	def __str__(self):
		return f"{self.post.title} - {self.heading}"

class BlogGallery(models.Model):
	post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='gallery_images')
	image = models.ImageField(upload_to='blog_gallery/')
	caption = models.CharField(max_length=255, blank=True, null=True)
	order = models.PositiveIntegerField()

	class Meta:
		ordering = ['order']

	def __str__(self):
		return f"{self.post.title} - Gallery Image {self.order}"
