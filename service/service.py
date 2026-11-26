import requests
from service.init_conf import get_config


def get_current_weather(location: str) -> dict:
    """
    Запросить текущую погоду
    :param location: интересующая локация (город)
    :return: data
    """

    key, base_url = get_config()

    trg_url = 'current.json'
    params = {
        'key': key,
        'q': location
    }

    url = base_url + trg_url

    data = requests.get(url, params=params).json()

    return data
