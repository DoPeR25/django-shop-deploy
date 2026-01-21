import requests
import sys

BASE_URL = "http://127.0.0.1:8000/api"


def run_test():
    print("--- ЗАПУСК ТЕСТОВОГО СЦЕНАРИЯ ---")

    # 1. Проверяем, есть ли товары
    print("\n1. Получаем список товаров...")
    try:
        r = requests.get(f"{BASE_URL}/products/")
        products = r.json()
    except Exception as e:
        print(f"ОШИБКА: Сервер недоступен. {e}")
        return

    if not products:
        print("!!! ВНИМАНИЕ: Список товаров пуст. Зайдите в админку и создайте товар.")
        return

    active_product = next((p for p in products if p['is_active']), None)

    if not active_product:
        print("!!! ВНИМАНИЕ: Нет активных товаров для теста.")
        return

    print(f"   Найден товар: {active_product['name']} (ID: {active_product['id']}, Цена: {active_product['price']})")

    # 2. Пытаемся создать заказ
    print("\n2. Отправляем запрос на создание заказа...")
    order_payload = {
        "product_id": active_product['id'],
        "quantity": 2
    }

    r_order = requests.post(f"{BASE_URL}/orders/", json=order_payload)

    if r_order.status_code == 201:
        order_data = r_order.json()
        print("   УСПЕХ! Заказ создан.")
        print(f"   ID Заказа: {order_data['id']}")
        print(f"   Сумма: {order_data['total_price']} (Ожидалось: {float(active_product['price']) * 2})")
    else:
        print(f"   ОШИБКА создания заказа: {r_order.status_code}")
        print(r_order.text)

    # 3. Тест ошибки (несуществующий товар)
    print("\n3. Тест ошибки (товар ID 9999)...")
    r_fail = requests.post(f"{BASE_URL}/orders/", json={"product_id": 9999, "quantity": 1})
    if r_fail.status_code == 404:
        print("   УСПЕХ! Система вернула 404, как и требовалось.")
    else:
        print(f"   Странный ответ: {r_fail.status_code}")


if __name__ == "__main__":
    run_test()