from django.core.management.base import BaseCommand
from blogs.models import Category, BlogPost
from datetime import date

class Command(BaseCommand):
    help = 'Seed dummy blog categories and posts.'

    def handle(self, *args, **options):
        categories = [
            {'name': 'Tech News'},
            {'name': 'Reviews'}, 
            {'name': 'Guides'},
        ]
        for cat in categories:
            obj, created = Category.objects.get_or_create(name=cat['name'])
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created category: {obj.name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Category exists: {obj.name}"))

        tech = Category.objects.get(name='Tech News')
        reviews = Category.objects.get(name='Reviews')
        guides = Category.objects.get(name='Guides')

        posts = [
            {
                'title': 'The Rise of AI Laptops',
                'author': 'Admin',
                'published_on': date(2025, 12, 1),
                'category': tech,
                'highlights': 'AI-powered laptops are changing the market.',
                'cover_image': '',  # Add a valid image path if needed
                'content': 'Full article about AI laptops...',
            },
            {
                'title': 'Best Laptops of 2025',
                'author': 'Editor',
                'published_on': date(2025, 11, 20),
                'category': reviews,
                'highlights': 'A roundup of the best laptops this year.',
                'cover_image': '',
                'content': 'Review content goes here...',
            },
            {
                'title': 'How to Choose a Laptop',
                'author': 'Tech Guru',
                'published_on': date(2025, 10, 5),
                'category': guides,
                'highlights': 'Tips for picking the right laptop.',
                'cover_image': '',
                'content': 'Guide content goes here...',
            },
        ]
        for data in posts:
            obj, created = BlogPost.objects.get_or_create(title=data['title'], defaults=data)
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created post: {obj.title}"))
            else:
                self.stdout.write(self.style.WARNING(f"Post exists: {obj.title}"))
        self.stdout.write(self.style.SUCCESS('Blog seeding complete.'))
    