from django.core.management.base import BaseCommand
from products.models import Laptop
from datetime import date

class Command(BaseCommand):
    help = 'Seed dummy laptops into the database.'

    def handle(self, *args, **options):
        laptops = [
            {
                'name': 'Dell Inspiron 15',
                'brand': 'Dell',
                'model_number': 'INS15-2022',
                'series': 'Inspiron',
                'release_date': date(2022, 5, 1),
                'os': 'Windows 11',
                'rating': 4.5,
                'user_rating_count': 120,
                'color': 'Silver',
                'stock_available': True,
                'available_in_stores': 5,
            },
            {
                'name': 'HP Pavilion x360',
                'brand': 'HP',
                'model_number': 'PAVX360-2023',
                'series': 'Pavilion',
                'release_date': date(2023, 2, 15),
                'os': 'Windows 11',
                'rating': 4.2,
                'user_rating_count': 85,
                'color': 'Blue',
                'stock_available': True,
                'available_in_stores': 3,
            },
            {
                'name': 'Apple MacBook Air M2',
                'brand': 'Apple',
                'model_number': 'MBA-M2-2022',
                'series': 'MacBook Air',
                'release_date': date(2022, 7, 10),
                'os': 'macOS Monterey',
                'rating': 4.8,
                'user_rating_count': 200,
                'color': 'Space Gray',
                'stock_available': True,
                'available_in_stores': 2,
            },
        ]
        for data in laptops:
            obj, created = Laptop.objects.get_or_create(name=data['name'], defaults=data)
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created: {obj.name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Already exists: {obj.name}"))
        self.stdout.write(self.style.SUCCESS('Laptop seeding complete.'))
