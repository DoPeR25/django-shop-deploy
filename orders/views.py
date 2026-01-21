import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from .models import Order
from .serializers import OrderSerializer


class OrderCreateAPI(APIView):
    def post(self, request):
        # 1. Получаем данные
        product_id = request.data.get('product_id')
        try:
            quantity = int(request.data.get('quantity', 1))
            if quantity <= 0:
                raise ValueError
        except (ValueError, TypeError):
            return Response({"error": "Количество должно быть положительным числом"},
                            status=status.HTTP_400_BAD_REQUEST)

        if not product_id:
            return Response({"error": "Не указан product_id"}, status=status.HTTP_400_BAD_REQUEST)

        # 2. Обращение к микросервису Products (с тайм-аутом!)
        products_service_url = f'http://127.0.0.1:8000/api/products/{product_id}/'

        try:
            response = requests.get(products_service_url, timeout=5)  # Ждем максимум 5 секунд

            if response.status_code == 404:
                return Response({"error": "Товар не найден в базе"}, status=status.HTTP_404_NOT_FOUND)

            if response.status_code != 200:
                return Response({"error": "Ошибка сервиса товаров"}, status=status.HTTP_502_BAD_GATEWAY)

            product_data = response.json()

        except requests.exceptions.ConnectionError:
            return Response({"error": "Сервис товаров недоступен (Connection refused)"},
                            status=status.HTTP_503_SERVICE_UNAVAILABLE)
        except requests.exceptions.Timeout:
            return Response({"error": "Сервис товаров долго не отвечает"}, status=status.HTTP_504_GATEWAY_TIMEOUT)

        # 3. Проверка бизнес-логики
        if not product_data.get('is_active'):
            return Response({"error": f"Товар '{product_data['name']}' снят с продажи"},
                            status=status.HTTP_400_BAD_REQUEST)

        # 4. Создание заказа (атомарно)
        with transaction.atomic():
            total_price = float(product_data['price']) * quantity

            order = Order.objects.create(
                product_id=product_id,
                product_name=product_data['name'],
                quantity=quantity,
                total_price=total_price
            )

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)