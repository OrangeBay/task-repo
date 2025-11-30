import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task.settings')
django.setup()

from product.models import Product, Category

def populate():
    # Create Categories
    cat_men, _ = Category.objects.get_or_create(name='Men', slug='men')
    cat_women, _ = Category.objects.get_or_create(name='Women', slug='women')

    products_data = [
        {
            'name': 'Men Winter Jacket',
            'category': cat_men,
            'price': 25.200,
            'discount_price': 63.000,
            'brand': 'Fashion',
            'description': 'Warm winter jacket for men.',
            'image': 'https://example.com/jacket1.jpg',
            'material': 'Polyester',
            'length': 'Regular',
        },
        {
            'name': 'Women Summer Dress',
            'category': cat_women,
            'price': 15.000,
            'discount_price': None,
            'brand': 'Chic',
            'description': 'Light summer dress.',
            'image': 'https://example.com/dress1.jpg',
            'material': 'Cotton',
            'length': 'Long',
        },
        {
            'name': 'Men Casual Shirt',
            'category': cat_men,
            'price': 12.500,
            'discount_price': 18.000,
            'brand': 'Casual',
            'description': 'Comfortable casual shirt.',
            'image': 'https://example.com/shirt1.jpg',
            'material': 'Cotton Blend',
            'length': 'Regular',
        },
        {
            'name': 'Women Winter Coat',
            'category': cat_women,
            'price': 45.000,
            'discount_price': 55.000,
            'brand': 'Elegant',
            'description': 'Stylish winter coat.',
            'image': 'https://example.com/coat1.jpg',
            'material': 'Wool',
            'length': 'Long',
        },
        {
            'name': 'Men Sports T-Shirt',
            'category': cat_men,
            'price': 8.000,
            'discount_price': None,
            'brand': 'Sporty',
            'description': 'Breathable sports t-shirt.',
            'image': 'https://example.com/tshirt1.jpg',
            'material': 'Polyester',
            'length': 'Short',
        },
    ]

    for p_data in products_data:
        product, created = Product.objects.get_or_create(
            name=p_data['name'],
            defaults=p_data
        )
        if created:
            print(f"Created product: {product.name}")
        else:
            print(f"Product already exists: {product.name}")

if __name__ == '__main__':
    populate()
