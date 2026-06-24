from rest_framework import serializers
from .models import Payment, Refund


class PaymentSerializer(serializers.ModelSerializer):
    order_number = serializers.CharField(source='order.order_number', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Payment
        fields = ['id', 'order', 'order_number', 'user', 'user_email', 'payment_method',
                  'amount', 'currency', 'status', 'transaction_id', 'gateway_response',
                  'failure_reason', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class PaymentCreateSerializer(serializers.Serializer):
    """Serializer for creating payment"""
    order_id = serializers.IntegerField()
    payment_method = serializers.ChoiceField(choices=['stripe', 'paypal', 'razorpay', 'cash_on_delivery'])


class RefundSerializer(serializers.ModelSerializer):
    order_number = serializers.CharField(source='order.order_number', read_only=True)
    payment_transaction_id = serializers.CharField(source='payment.transaction_id', read_only=True)
    
    class Meta:
        model = Refund
        fields = ['id', 'payment', 'payment_transaction_id', 'order', 'order_number',
                  'amount', 'reason', 'status', 'transaction_id', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


