from rest_framework import serializers
from .models import Order, OrderItem, Cart


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_slug = serializers.CharField(source='product.slug', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'product_slug', 'quantity',
                  'unit_price', 'discount', 'total', 'base_price', 'is_dynamic_price',
                  'pricing_rule_id', 'created_at']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'user', 'user_email', 'order_number', 'subtotal', 'discount',
                  'tax', 'shipping_cost', 'total', 'status', 'shipping_address',
                  'shipping_city', 'shipping_country', 'shipping_postal_code',
                  'shipping_phone', 'payment_method', 'payment_status', 'payment_id',
                  'is_negotiated', 'negotiation_session_id', 'notes', 'items',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'order_number', 'created_at', 'updated_at']


class OrderCreateSerializer(serializers.Serializer):
    """Serializer for creating order"""
    shipping_address = serializers.CharField()
    shipping_city = serializers.CharField()
    shipping_country = serializers.CharField()
    shipping_postal_code = serializers.CharField()
    shipping_phone = serializers.CharField()
    payment_method = serializers.ChoiceField(choices=['stripe', 'paypal', 'razorpay', 'cash_on_delivery'])
    notes = serializers.CharField(required=False, allow_blank=True)


class CartSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_price = serializers.DecimalField(source='product.base_price', max_digits=10, decimal_places=2, read_only=True)
    product_image = serializers.ImageField(source='product.image', read_only=True)
    total = serializers.SerializerMethodField()
    
    class Meta:
        model = Cart
        fields = ['id', 'product', 'product_name', 'product_price', 'product_image',
                  'quantity', 'total', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_total(self, obj):
        return obj.product.base_price * obj.quantity


class CartAddSerializer(serializers.Serializer):
    """Serializer for adding item to cart"""
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(default=1, min_value=1)


