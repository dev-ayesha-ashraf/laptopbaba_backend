from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Category, BlogPost
from .serializers import CategorySerializer, BlogPostSerializer

class CategoryViewSet(viewsets.ModelViewSet):
	queryset = Category.objects.all()
	serializer_class = CategorySerializer

class BlogPostViewSet(viewsets.ModelViewSet):
	queryset = BlogPost.objects.all()
	serializer_class = BlogPostSerializer

	@action(
		detail=False,
		methods=['get'],
		url_path='by-slug/(?P<slug>[^/.]+)',
		description="Retrieve a blog post and all related sections/gallery by its slug."
	)
	def by_slug(self, request, slug=None):
		try:
			post = BlogPost.objects.get(slug=slug)
		except BlogPost.DoesNotExist:
			return Response({'detail': 'Not found.'}, status=404)
		serializer = self.get_serializer(post)
		return Response(serializer.data)
