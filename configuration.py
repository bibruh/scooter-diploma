import os

URL_SERVICE = os.getenv("SCOOTER_URL", "").strip().rstrip("/")
CREATE_ORDER_PATH = "/api/v1/orders"
GET_ORDER_PATH = "/api/v1/orders/track"
TIMEOUT = 15