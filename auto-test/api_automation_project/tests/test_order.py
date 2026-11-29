
import requests


# Адрес нового сервера
BASE_URL = "https://cd962090-ab43-4de8-86da-c806d866d894.serverhub.praktikum-services.ru"


def test_create_order_and_get_order():

    # 1. Подготавливаем данные заказа
    order_body = {
        "firstName": "Alina",
        "lastName": "Test",
        "address": "Test address, 10",
        "metroStation": 4,
        "phone": "+79999999999",
        "rentTime": 5,
        "deliveryDate": "2026-12-01",
        "comment": "Test order",
        "color": ["BLACK"]
    }

    # 2. Создаём заказ
    create_response = requests.post(
        f"{BASE_URL}/api/v1/orders",
        json=order_body,
        timeout=10
    )

    # 3. Проверяем создание заказа
    assert create_response.status_code == 201, (
        f"Не удалось создать заказ. "
        f"Статус: {create_response.status_code}. "
        f"Ответ: {create_response.text}"
    )

    # 4. Сохраняем номер трека
    track = create_response.json()["track"]

    # 5. Получаем заказ по треку
    get_response = requests.get(
        f"{BASE_URL}/api/v1/orders/track",
        params={"t": track},
        timeout=10
    )

    # 6. Проверяем код ответа
    assert get_response.status_code == 200, (
        f"Не удалось получить заказ. "
        f"Статус: {get_response.status_code}. "
        f"Ответ: {get_response.text}"
    )
## Мылтыкбаева Алина, 49-я когорта — Финальный проект. Инженер по тестированию плюс