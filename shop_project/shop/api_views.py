from rest_framework import viewsets, filters

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    """
    REST API /api/products/ — სრული CRUD (მოთხოვნა #16-19):

    GET     /api/products/        -> სია
    POST    /api/products/        -> შექმნა
    GET     /api/products/{id}/   -> ერთი ობიექტი
    PUT     /api/products/{id}/   -> სრული განახლება
    PATCH   /api/products/{id}/   -> ნაწილობრივი განახლება
    DELETE  /api/products/{id}/   -> წაშლა
    """
    queryset = Product.objects.all().select_related('category')
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'created_at']


class CategoryViewSet(viewsets.ModelViewSet):
    """REST API /api/categories/ — CRUD კატეგორიებისთვის."""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
