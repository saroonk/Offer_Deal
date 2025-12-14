import os
import django
import random
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'offer_deal_project.settings')
django.setup()

from django.contrib.auth.models import User
from offers.models import Category, Offer

def seed_offers():
    user = User.objects.filter(username='admin').first()
    if not user:
        print("Admin user not found. Please run create_admin.py first.")
        return

    categories = {
        'Food': Category.objects.get_or_create(name='Food')[0],
        'Snacks': Category.objects.get_or_create(name='Snacks')[0],
        'Electronics': Category.objects.get_or_create(name='Electronics')[0],
        'Fashion': Category.objects.get_or_create(name='Fashion')[0],
        'Services': Category.objects.get_or_create(name='Services')[0],
    }

    offers_data = [
        {
            "shop_name": "Burger King",
            "product_name": "Whopper Meal",
            "category": categories['Food'],
            "original_price": 12.99,
            "offer_price": 8.99,
            "location": "Downtown",
        },
        {
            "shop_name": "Nike Store",
            "product_name": "Air Max 270",
            "category": categories['Fashion'],
            "original_price": 150.00,
            "offer_price": 119.99,
            "location": "Mall of America",
        },
        {
            "shop_name": "Tech World",
            "product_name": "Sony Headphones",
            "category": categories['Electronics'],
            "original_price": 299.99,
            "offer_price": 249.99,
            "location": "City Center",
        },
        {
            "shop_name": "Starbucks",
            "product_name": "Frappuccino BOGO",
            "category": categories['Snacks'],
            "original_price": 10.00,
            "offer_price": 5.00,
            "location": "Main St",
        },
        {
            "shop_name": "Spa Serenity",
            "product_name": "Full Body Massage",
            "category": categories['Services'],
            "original_price": 80.00,
            "offer_price": 49.99,
            "location": "West End",
        },
        {
            "shop_name": "Pizza Hut",
            "product_name": "Large Pepperoni",
            "category": categories['Food'],
            "original_price": 18.00,
            "offer_price": 12.00,
            "location": "Downtown",
        },
        {
            "shop_name": "H&M",
            "product_name": "Summer Dress",
            "category": categories['Fashion'],
            "original_price": 35.00,
            "offer_price": 20.00,
            "location": "Mall of America",
        },
         {
            "shop_name": "Best Buy",
            "product_name": "4K Samsung TV",
            "category": categories['Electronics'],
            "original_price": 600.00,
            "offer_price": 450.00,
            "location": "City Center",
        },
         {
            "shop_name": "Dunkin Donuts",
            "product_name": "Dozen Donuts",
            "category": categories['Snacks'],
            "original_price": 15.00,
            "offer_price": 9.99,
            "location": "Main St",
        },
        {
            "shop_name": "Car Wash Pro",
            "product_name": "Premium Wash",
            "category": categories['Services'],
            "original_price": 25.00,
            "offer_price": 15.00,
            "location": "West End",
        },
    ]

    for data in offers_data:
        Offer.objects.create(
            user=user,
            shop_name=data['shop_name'],
            product_name=data['product_name'],
            category=data['category'],
            original_price=data['original_price'],
            offer_price=data['offer_price'],
            start_date=timezone.now().date(),
            due_date=timezone.now().date() + timedelta(days=random.randint(5, 30)),
            location=data['location'],
            description="Great deal!",
        )
    
    print("Successfully seeded 10 demo offers.")

if __name__ == '__main__':
    seed_offers()
