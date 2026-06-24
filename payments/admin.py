from django.contrib import admin
from .models import Payment, Refund


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'user', 'payment_method', 'amount', 'status', 'created_at')
    list_filter = ('payment_method', 'status')
    search_fields = ('order__order_number', 'user__email')


@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):
    list_display = ('id', 'payment', 'order', 'amount', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('order__order_number',)
