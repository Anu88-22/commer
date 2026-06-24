from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product, Category, ProductImage, InventoryLog
from .serializers import (
    ProductSerializer, ProductListSerializer, CategorySerializer,
    ProductImageSerializer, InventoryLogSerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    """Category CRUD"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']


class ProductViewSet(viewsets.ModelViewSet):
    """Product CRUD"""
    queryset = Product.objects.filter(is_active=True)
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_active']
    search_fields = ['name', 'description', 'sku', 'tags']
    ordering_fields = ['created_at', 'base_price', 'name']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ProductListSerializer
        return ProductSerializer
    
    @action(detail=True, methods=['get'])
    def similar_products(self, request, pk=None):
        """Get similar products"""
        product = self.get_object()
        similar = Product.objects.filter(
            category=product.category,
            is_active=True
        ).exclude(id=product.id)[:5]
        serializer = ProductListSerializer(similar, many=True)
        return Response(serializer.data)


class InventoryLogViewSet(viewsets.ReadOnlyModelViewSet):
    """Inventory Logs (Read Only)"""
    queryset = InventoryLog.objects.all()
    serializer_class = InventoryLogSerializer
    permission_classes = [IsAdminUser]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['product', 'reason']


def product_list_page(request):
    """Server-rendered product list"""
    products = Product.objects.filter(is_active=True)[:20]
    categories = Category.objects.all()
    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
    })


def product_detail_page(request, slug):
    """Server-rendered product detail"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    similar = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    return render(request, 'products/product_detail.html', {
        'product': product,
        'similar_products': similar,
    })


def home_page(request):
    """Homepage view"""
    featured_products = Product.objects.filter(is_active=True)[:6]
    categories = Category.objects.all()[:8]
    return render(request, 'home.html', {
        'featured_products': featured_products,
        'categories': categories,
    })
