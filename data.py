from datetime import date, timedelta


def make_order_body():
    return {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "Москва, улица Ленина, 10",
        "metroStation": "5",
        "phone": "+79991234567",
        "rentTime": 2,
        "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
        "comment": "Тестовый заказ",
        "color": ["BLACK"],
    }
