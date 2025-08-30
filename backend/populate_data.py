import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from products.models import Category, Product

def populate_data():
    # Create categories
    categories_data = [
        {'name': 'Electronics', 'description': 'Latest electronic gadgets and devices'},
        {'name': 'Clothing', 'description': 'Fashion and apparel for all occasions'},
        {'name': 'Books', 'description': 'Books across various genres and topics'},
        {'name': 'Home & Garden', 'description': 'Everything for your home and garden'},
    ]
    
    categories = {}
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        categories[cat_data['name']] = category
        if created:
            print(f"Created category: {category.name}")
    
    # Create products
    products_data = [
        {
            'name': 'Wireless Headphones',
            'description': 'High-quality wireless headphones with noise cancellation',
            'price': 199.99,
            'category': 'Electronics',
            'image_url': 'https://images.pexels.com/photos/3394650/pexels-photo-3394650.jpeg',
            'stock_quantity': 50
        },
        {
            'name': 'Smartphone',
            'description': 'Latest smartphone with advanced camera and long battery life',
            'price': 699.99,
            'category': 'Electronics',
            'image_url': 'https://images.pexels.com/photos/699122/pexels-photo-699122.jpeg',
            'stock_quantity': 30
        },
        {
            'name': 'Laptop',
            'description': 'Powerful laptop for work and gaming',
            'price': 1299.99,
            'category': 'Electronics',
            'image_url': 'https://images.pexels.com/photos/18105/pexels-photo.jpg',
            'stock_quantity': 20
        },
        {
            'name': 'Cotton T-Shirt',
            'description': 'Comfortable cotton t-shirt in various colors',
            'price': 29.99,
            'category': 'Clothing',
            'image_url': 'https://images.pexels.com/photos/996329/pexels-photo-996329.jpeg',
            'stock_quantity': 100
        },
        {
            'name': 'Denim Jeans',
            'description': 'Classic denim jeans with perfect fit',
            'price': 79.99,
            'category': 'Clothing',
            'image_url': 'https://images.pexels.com/photos/1598507/pexels-photo-1598507.jpeg',
            'stock_quantity': 75
        },
        {
            'name': 'Programming Book',
            'description': 'Learn modern web development techniques',
            'price': 49.99,
            'category': 'Books',
            'image_url': 'https://images.pexels.com/photos/159711/books-bookstore-book-reading-159711.jpeg',
            'stock_quantity': 40
        },
        {
            'name': 'Coffee Table',
            'description': 'Modern wooden coffee table for your living room',
            'price': 299.99,
            'category': 'Home & Garden',
            'image_url': 'https://images.pexels.com/photos/1350789/pexels-photo-1350789.jpeg',
            'stock_quantity': 15
        },
        {
            'name': 'Plant Pot',
            'description': 'Beautiful ceramic plant pot for indoor plants',
            'price': 24.99,
            'category': 'Home & Garden',
            'image_url': 'https://images.pexels.com/photos/1005058/pexels-photo-1005058.jpeg',
            'stock_quantity': 60
        }
    ]
    
    for product_data in products_data:
        category_name = product_data.pop('category')
        product_data['category'] = categories[category_name]
        
        product, created = Product.objects.get_or_create(
            name=product_data['name'],
            defaults=product_data
        )
        if created:
            print(f"Created product: {product.name}")

if __name__ == '__main__':
    populate_data()
    print("Data population completed!")