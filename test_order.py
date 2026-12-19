# Дмитрий Абрамов, 50-я когорта, дипломный проект
import unittest

import configuration
import data
import sender_stand_request as api


class TestOrder(unittest.TestCase):
    def test_get_order_by_track(self):
        self.assertTrue(
            configuration.URL_SERVICE,
            "Укажите адрес учебного стенда в SCOOTER_URL или configuration.py",
        )
        created = api.create_order(data.make_order_body())
        self.assertIn(created.status_code, (200, 201), created.text)
        track = created.json().get("track")
        self.assertNotIn(track, (None, ""), "При создании заказа не получен трек")

        response = api.get_order_by_track(track)
        self.assertEqual(response.status_code, 200, response.text)
