from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=3)
    discount_price = models.DecimalField(max_digits=10, decimal_places=3, null=True, blank=True)
    brand = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField()
    image = models.URLField(null=True, blank=True)
    
    # Specifications from the image
    material = models.CharField(max_length=100, null=True, blank=True)
    length = models.CharField(max_length=50, null=True, blank=True) # e.g. Regular

    def __str__(self):
        return self.name

class Review(models.Model):
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField() # 1-5 stars ideally
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for {self.product.name} by {self.user.username}"

class Favorite(models.Model):
    product = models.ForeignKey(Product, related_name='favorited_by', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('product', 'user')

    def __str__(self):
        return f"{self.user.username} likes {self.product.name}"
