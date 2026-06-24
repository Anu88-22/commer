"""
URL configuration for ecommerce_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from django.conf import settings
from django.conf.urls.static import static
from products.views import (
    ProductViewSet,
    CategoryViewSet,
    InventoryLogViewSet,
    product_list_page,
    product_detail_page,
    home_page,
)
from pricing.views import PricingRuleViewSet, DynamicPriceViewSet, PriceHistoryViewSet, get_price_quote
from negotiation.views import NegotiationSessionViewSet, NegotiationMessageViewSet
from orders.views import OrderViewSet, CartViewSet
from payments.views import PaymentViewSet, RefundViewSet
from users.views import UserRegistrationView, login_view, UserProfileView, UserListView
from rest_framework_simplejwt.views import TokenRefreshView


router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'inventory-logs', InventoryLogViewSet, basename='inventory-log')
router.register(r'pricing-rules', PricingRuleViewSet, basename='pricing-rule')
router.register(r'dynamic-prices', DynamicPriceViewSet, basename='dynamic-price')
router.register(r'price-history', PriceHistoryViewSet, basename='price-history')
router.register(r'negotiations', NegotiationSessionViewSet, basename='negotiation-session')
router.register(r'negotiation-messages', NegotiationMessageViewSet, basename='negotiation-message')
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'payments', PaymentViewSet, basename='payment')
router.register(r'refunds', RefundViewSet, basename='refund')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page, name='home'),
    path('products/', product_list_page, name='product-list'),
    path('products/<slug:slug>/', product_detail_page, name='product-detail'),
    path('api/auth/register/', UserRegistrationView.as_view(), name='register'),
    path('api/auth/login/', login_view, name='login'),
    path('api/auth/profile/', UserProfileView.as_view(), name='profile'),
    path('api/auth/users/', UserListView.as_view(), name='user-list'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/pricing/quote/', get_price_quote, name='price-quote'),
    path('api/', include(router.urls)),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
