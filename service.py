import requests
import logging
import time
from init_conf import get_config

logger = logging.getLogger('service')
logger.setLevel('DEBUG')
handler = logging.FileHandler('service.log')
formatter = logging.Formatter(fmt='%(name)s|%(levelname)s|%(message)s: %(asctime)s', datefmt=time.strftime('%Y-%m-%d %H:%M:%S'))
handler.setFormatter(formatter)
logger.addHandler(handler)


def get_current_weather(location: str) -> dict:
    """
    Запросить текущую погоду
    :param location: интересующая локация (город)
    :return: data
    """

    logger.debug(f'service get location: {location}')
    key, base_url = get_config()

    trg_url = 'current.json'
    params = {
        'key': key,
        'q': location
    }

    url = base_url + trg_url

    data = requests.get(url, params=params).json()

    return data
