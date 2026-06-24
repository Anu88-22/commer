"""
Script to create sample data for the e-commerce platform
Run this to populate the database with sample products and categories
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from products.models import Category, Product
from users.models import User, UserProfile

print("Creating sample data...")

# Create categories
categories_data = [
    {'name': 'Electronics', 'slug': 'electronics', 'description': 'Electronic devices and gadgets'},
    {'name': 'Clothing', 'slug': 'clothing', 'description': 'Fashion and apparel'},
    {'name': 'Books', 'slug': 'books', 'description': 'Books and literature'},
    {'name': 'Home & Garden', 'slug': 'home-garden', 'description': 'Home improvement and garden supplies'},
]

categories = {}
for cat_data in categories_data:
    category, created = Category.objects.get_or_create(
        slug=cat_data['slug'],
        defaults={
            'name': cat_data['name'],
            'description': cat_data['description']
        }
    )
    categories[cat_data['slug']] = category
    if created:
        print(f"✓ Created category: {category.name}")

# Create products
products_data = [
    {
        'name': 'Smartphone Pro Max',
        'slug': 'smartphone-pro-max',
        'description': 'Latest generation smartphone with advanced AI features, 128GB storage, and premium camera system.',
        'category': 'electronics',
        'sku': 'ELEC-001',
        'base_price': 999.99,
        'cost_price': 600.00,
        'min_price': 799.99,
        'max_price': 1199.99,
        'stock_quantity': 50,
    },
    {
        'name': 'Wireless Headphones',
        'slug': 'wireless-headphones',
        'description': 'Premium noise-cancelling wireless headphones with 30-hour battery life.',
        'category': 'electronics',
        'sku': 'ELEC-002',
        'base_price': 299.99,
        'cost_price': 150.00,
        'min_price': 249.99,
        'max_price': 349.99,
        'stock_quantity': 100,
    },
    {
        'name': 'Laptop Ultra',
        'slug': 'laptop-ultra',
        'description': 'High-performance laptop with 16GB RAM, 512GB SSD, and latest processor.',
        'category': 'electronics',
        'sku': 'ELEC-003',
        'base_price': 1299.99,
        'cost_price': 800.00,
        'min_price': 1099.99,
        'max_price': 1499.99,
        'stock_quantity': 30,
    },
    {
        'name': 'Designer T-Shirt',
        'slug': 'designer-tshirt',
        'description': 'Premium cotton t-shirt with modern design, available in multiple colors.',
        'category': 'clothing',
        'sku': 'CLOTH-001',
        'base_price': 49.99,
        'cost_price': 20.00,
        'min_price': 39.99,
        'max_price': 59.99,
        'stock_quantity': 200,
    },
    {
        'name': 'Python Programming Book',
        'slug': 'python-programming-book',
        'description': 'Comprehensive guide to Python programming with practical examples and exercises.',
        'category': 'books',
        'sku': 'BOOK-001',
        'base_price': 39.99,
        'cost_price': 15.00,
        'min_price': 29.99,
        'max_price': 49.99,
        'stock_quantity': 150,
    },
    {
        'name': 'Garden Tool Set',
        'slug': 'garden-tool-set',
        'description': 'Complete garden tool set with ergonomic handles and durable construction.',
        'category': 'home-garden',
        'sku': 'HOME-001',
        'base_price': 79.99,
        'cost_price': 40.00,
        'min_price': 59.99,
        'max_price': 99.99,
        'stock_quantity': 75,
    },
    {
        'name': 'Smart Watch',
        'slug': 'smart-watch',
        'description': 'Feature-rich smartwatch with health tracking, GPS, and long battery life.',
        'category': 'electronics',
        'sku': 'ELEC-004',
        'base_price': 399.99,
        'cost_price': 200.00,
        'min_price': 349.99,
        'max_price': 449.99,
        'stock_quantity': 60,
    },
    {
        'name': 'Coffee Maker Deluxe',
        'slug': 'coffee-maker-deluxe',
        'description': 'Professional-grade coffee maker with programmable settings and thermal carafe.',
        'category': 'home-garden',
        'sku': 'HOME-002',
        'base_price': 149.99,
        'cost_price': 80.00,
        'min_price': 129.99,
        'max_price': 179.99,
        'stock_quantity': 40,
    },
]

for prod_data in products_data:
    category = categories[prod_data.pop('category')]
    slug = prod_data['slug']
    
    product, created = Product.objects.get_or_create(
        slug=slug,
        defaults={
            **prod_data,
            'category': category,
            'is_active': True,
        }
    )
    if created:
        print(f"✓ Created product: {product.name}")
    else:
        print(f"  Product already exists: {product.name}")

print("\n✅ Sample data created successfully!")
print("\nYou can now:")
print("  - Visit http://127.0.0.1:8000/ to see the homepage")
print("  - Visit http://127.0.0.1:8000/admin/ to manage products")
print("  - Visit http://127.0.0.1:8000/api/products/ to see the API")


