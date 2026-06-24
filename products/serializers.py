from rest_framework import serializers
from .models import Product, Category, ProductImage, InventoryLog


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'parent', 'created_at']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'alt_text', 'is_primary', 'order']


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    is_in_stock = serializers.BooleanField(read_only=True)
    is_low_stock = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'description', 'category', 'category_name', 
                  'sku', 'base_price', 'cost_price', 'min_price', 'max_price',
                  'stock_quantity', 'low_stock_threshold', 'is_active', 'image',
                  'weight', 'dimensions', 'tags', 'attributes', 'is_in_stock',
                  'is_low_stock', 'images', 'created_at', 'updated_at']


class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_in_stock = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'category_name', 'base_price', 'image',
                  'stock_quantity', 'is_in_stock', 'created_at']


class InventoryLogSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = InventoryLog
        fields = ['id', 'product', 'product_name', 'quantity_change', 'previous_quantity',
                  'new_quantity', 'reason', 'notes', 'created_at']


