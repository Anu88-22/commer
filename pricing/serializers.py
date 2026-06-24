from rest_framework import serializers
from .models import PricingRule, PriceHistory, DynamicPrice


class PricingRuleSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = PricingRule
        fields = ['id', 'name', 'description', 'product', 'product_name', 'category',
                  'category_name', 'min_quantity', 'customer_segment', 'discount_type',
                  'discount_value', 'is_active', 'start_date', 'end_date', 'created_at']


class PriceHistorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = PriceHistory
        fields = ['id', 'product', 'product_name', 'base_price', 'final_price',
                  'customer_segment', 'quantity', 'demand_factor', 'competition_price',
                  'stock_level', 'seasonality_factor', 'was_purchased', 'created_at']


class DynamicPriceSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = DynamicPrice
        fields = ['id', 'product', 'product_name', 'user', 'user_email', 'base_price',
                  'suggested_price', 'confidence_score', 'factors', 'is_applied',
                  'created_at', 'expires_at']


class PriceQuoteSerializer(serializers.Serializer):
    """Serializer for price quote requests"""
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(default=1, min_value=1)
    customer_segment = serializers.CharField(required=False)


