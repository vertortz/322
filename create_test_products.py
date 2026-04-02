#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from catalog.models import Category, Product
from decimal import Decimal

clothes = Category.objects.get(slug='clothes')

products_data = [
    {'name': 'Black Dress', 'slug': 'black-dress', 'description': 'Beautiful black dress for parties', 'price': Decimal('15000'), 'old_price': Decimal('20000'), 'stock': 5},
    {'name': 'Summer Dress', 'slug': 'summer-dress', 'description': 'Lightweight summer dress with pattern', 'price': Decimal('8500'), 'stock': 0},
    {'name': 'Casual Shirt', 'slug': 'casual-shirt', 'description': 'Comfortable casual shirt for everyday wear', 'price': Decimal('5500'), 'stock': 12},
    {'name': 'Jeans', 'slug': 'jeans', 'description': 'Classic blue jeans with perfect fit', 'price': Decimal('12000'), 'stock': 3},
    {'name': 'Winter Coat', 'slug': 'winter-coat', 'description': 'Warm winter dress coat', 'price': Decimal('45000'), 'stock': 2},
    {'name': 'T-shirt', 'slug': 't-shirt', 'description': 'Basic t-shirt made from cotton', 'price': Decimal('3500'), 'stock': 20},
]

for data in products_data:
    product = Product.objects.create(category=clothes, **data, is_active=True)
    print(f'✓ Создан товар: {product.name} ({product.price} тг, stock={product.stock})')

print(f'\nВсего товаров в категории "clothes": {clothes.products.count()}')
