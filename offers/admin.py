from django.contrib import admin
from .models import Category, Offer

from unfold.admin import ModelAdmin

@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ('name', 'created_at')

@admin.register(Offer)
class OfferAdmin(ModelAdmin):
    list_display = ('product_name', 'shop_name', 'category', 'offer_price', 'start_date', 'due_date', 'is_active_offer')
    list_filter = ('category', 'location')
    search_fields = ('product_name', 'shop_name', 'location')
