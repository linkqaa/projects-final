
import requests


class OrderApi:

    def __init__(self, base_url):
        self.base_url = base_url

    # Создание заказа
    def create_order(self, order_body):
        return requests.post(
            f"{self.base_url}/api/v1/orders",
            json=order_body,
            timeout=10
        )

    # Получение заказа по треку
    def get_order_by_track(self, track):
        return requests.get(
            f"{self.base_url}/api/v1/orders/track",
            params={"t": track},
            timeout=10
        )
