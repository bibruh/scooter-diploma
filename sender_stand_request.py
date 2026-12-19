import requests

import configuration as config


def create_order(body):
    return requests.post(
        config.URL_SERVICE + config.CREATE_ORDER_PATH,
        json=body,
        timeout=config.TIMEOUT,
    )


def get_order_by_track(track):
    return requests.get(
        config.URL_SERVICE + config.GET_ORDER_PATH,
        params={"t": track},
        timeout=config.TIMEOUT,
    )
