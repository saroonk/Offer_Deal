from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

class Offer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    shop_name = models.CharField(max_length=200)
    product_name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    offer_price = models.DecimalField(max_digits=10, decimal_places=2)
    start_date = models.DateField()
    due_date = models.DateField()
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='offer_images/', blank=True, null=True)
    image2 = models.ImageField(upload_to='offer_images/', blank=True, null=True)
    image3 = models.ImageField(upload_to='offer_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} at {self.shop_name}"

    @property
    def is_active_offer(self):
        today = timezone.now().date()
        return self.start_date <= today <= self.due_date

    @property
    def discount_percentage(self):
        if self.original_price > 0:
            discount = ((self.original_price - self.offer_price) / self.original_price) * 100
            return int(discount)
        return 0
