from django.contrib import admin
from django.urls import path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from products.views import ProductListAPI, ProductDetailAPI, index_view
from orders.views import OrderCreateAPI

# --- ВОТ ЭТОГО БЛОКА НЕ ХВАТАЛО ---
schema_view = get_schema_view(
    openapi.Info(
        title="Store API",
        default_version='v1',
        description="API для управления товарами и заказами",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)
# ----------------------------------

urlpatterns = [
    path('admin/', admin.site.urls),

    # ИНТЕРФЕЙС МАГАЗИНА (Главная страница)
    path('shop/', index_view, name='shop-ui'),

    # API
    path('api/products/', ProductListAPI.as_view(), name='product-list'),
    path('api/products/<int:pk>/', ProductDetailAPI.as_view(), name='product-detail'),
    path('api/orders/', OrderCreateAPI.as_view(), name='order-create'),

    # Swagger (Документация)
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),

    # Редирект с пустого пути на документацию
    path('', schema_view.with_ui('swagger', cache_timeout=0), name='home'),
]