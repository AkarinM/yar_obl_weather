import unittest
from unittest.mock import patch, MagicMock
from service import get_current_weather


FAKE_API_RESPONSE = {
    "current": {
        "temp_c": 15.5,
        "condition": {"text": "Partly cloudy"},
    }
}


class TestService(unittest.TestCase):
    def setUp(self):
        # Общий мок конфига: ключ, который должен попасть в запрос
        self.config_patcher = patch('service.get_config')
        self.mock_get_config = self.config_patcher.start()
        self.mock_get_config.return_value = (
            "TEST_KEY_123",
            "https://api.example.com/current.json",
        )

        # Общий мок requests.get — сеть нам не нужна
        self.requests_patcher = patch("service.requests.get")
        self.mock_requests_get = self.requests_patcher.start()

        self.addCleanup(self.config_patcher.stop)
        self.addCleanup(self.requests_patcher.stop)

    def _make_response(self, status_code=200, json_data=None, text=""):
        response = MagicMock()
        response.status_code = status_code
        response.text = text
        response.json.return_value = json_data or {}
        return response

    def test_success(self):
        """Успешный ответ: ключ из конфига попадает в запрос, данные парсятся."""
        self.mock_requests_get.return_value = self._make_response(
            status_code=200, json_data=FAKE_API_RESPONSE
        )

        result = get_current_weather("Moscow")

        # get_config вызван
        self.mock_get_config.assert_called_once()

        # Параметры запроса к API
        args, kwargs = self.mock_requests_get.call_args

        self.assertEqual(kwargs["params"]["key"], "TEST_KEY_123")
        self.assertEqual(kwargs["params"]["q"], "Moscow")

        # Результат
        self.assertEqual(result['current']["temp_c"], 15.5)
        self.assertEqual(result['current']["condition"]['text'], "Partly cloudy")

    # def test_api_error(self):
    #     """API вернул 429 (лимиты) -> функция пробрасывает ошибку."""
    #     self.mock_requests_get.return_value = self._make_response(
    #         status_code=429, text="Too many requests"
    #     )
    #
    #     with self.assertRaises(Exception):  # замените на ваше исключение
    #         get_current_weather("Moscow")
    #
    # def test_timeout(self):
    #     """Таймаут запроса обрабатывается."""
    #     import requests
    #     self.mock_requests_get.side_effect = requests.Timeout("timeout")
    #
    #     with self.assertRaises(Exception):
    #         get_current_weather("Moscow")