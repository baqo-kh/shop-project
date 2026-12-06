from django.core.management.base import BaseCommand

from shop.models import Category, Product


class Command(BaseCommand):
    help = 'ავსებს ბაზას სატესტო კატეგორიებითა და პროდუქტებით (დემოსთვის).'

    def handle(self, *args, **options):
        categories = {
            'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Smart Watch'],
            'Books': ['Django for Beginners', 'Clean Code', 'Atomic Habits'],
            'Clothing': ['T-Shirt', 'Jeans', 'Jacket'],
        }

        for cat_name, products in categories.items():
            category, _ = Category.objects.get_or_create(
                name=cat_name,
                defaults={'description': f'{cat_name} category'},
            )
            for i, product_name in enumerate(products, start=1):
                Product.objects.get_or_create(
                    name=product_name,
                    defaults={
                        'category': category,
                        'description': f'{product_name} — high quality item.',
                        'price': 10 * i + 9.99,
                        'stock': 20,
                        'is_available': True,
                    },
                )

        self.stdout.write(self.style.SUCCESS('სატესტო მონაცემები წარმატებით დაემატა!'))
