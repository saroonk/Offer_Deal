import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'offer_deal_project.settings')
django.setup()

from offers.models import Category

categories = ['Food', 'Dry Fruits', 'Snacks', 'Electronics', 'Fashion', 'Services']
for name in categories:
    Category.objects.get_or_create(name=name)
    print(f"Created category: {name}")
