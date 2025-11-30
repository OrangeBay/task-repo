from rest_framework import serializers
from .models import Product, Review, Favorite, Category
from django.db.models import Avg

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']

class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user', 'rating', 'comment', 'created_at']

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    is_favorite = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'category', 'name', 'price', 'discount_price', 'brand', 
            'description', 'image', 'material', 
            'length', 'reviews', 'average_rating', 'is_favorite'
        ]

    def get_average_rating(self, obj: Product) -> float:
        avg = obj.reviews.aggregate(Avg('rating')).get('rating__avg')
        return round(avg, 1) if avg else 0.0

    def get_is_favorite(self, obj: Product) -> bool:
        user = self.context.get('request').user
        if user and user.is_authenticated:
            return Favorite.objects.filter(user=user, product=obj).exists()
        return False

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = ['id', 'product', 'user']
        read_only_fields = ['user']
