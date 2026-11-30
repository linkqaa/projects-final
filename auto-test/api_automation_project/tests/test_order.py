
from api.order_api import OrderApi
from data.order_data import get_order_body


BASE_URL = "https://216b0dca-dbed-4da4-9a5f-75ee8d902d36.serverhub.praktikum-services.ru"


def test_create_order_and_get_order():

    # 1 Создаём объект для работы с API
    order_api = OrderApi(BASE_URL)

    # 2 Получаем тестовые данные
    order_body = get_order_body()

    # 3 Создаём заказ
    create_response = order_api.create_order(order_body)

    # 4 Проверяем создание заказа
    assert create_response.status_code == 201

    # 5 Сохраняем номер трека
    track = create_response.json()["track"]

    # 6 Получаем заказ по треку
    get_response = order_api.get_order_by_track(track)

    # 7 Проверяем код ответа
    assert get_response.status_code == 200

## Мылтыкбаева Алина, 49-я когорта — Финальный проект. Инженер по тестированию плюс