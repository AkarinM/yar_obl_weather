import unittest
from unittest.mock import patch
from app import app

FAKE_API_RESPONSE = {
    "current": {
        "temp_c": 15.5,
        "condition": {"text": "Partly cloudy"},
    }
}


class TestGetWeatherEndpoint(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        app.config['WTF_CSRF_ENABLED'] = False

        self.app = app.test_client()

        self.mock_get_config = patch('app.get_current_weather').start()
        self.mock_get_config.return_value = FAKE_API_RESPONSE

    @patch('app.get_weather')
    def test_get_weather_ok(self, mock_get_weather):
        mock_get_weather.return_value = {"temp": 5, "location": "Yaroslavl"}

        resp = self.app.post('/weather/', data={"location": "Yaroslavl"})

        self.assertEqual(resp.status_code, 200)

