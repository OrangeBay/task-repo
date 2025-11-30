from django.urls import path
from .views import ProductListAPIView, ProductDetailAPIView, CreateReviewAPIView, ToggleFavoriteAPIView

urlpatterns = [
    path('products/', ProductListAPIView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product-detail'),
    path('products/<int:product_id>/review/', CreateReviewAPIView.as_view(), name='create-review'),
    path('products/<int:product_id>/favorite/', ToggleFavoriteAPIView.as_view(), name='toggle-favorite'),
]
