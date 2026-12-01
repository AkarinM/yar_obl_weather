import configparser


def get_config():
    config = configparser.ConfigParser()
    config.read('.ini')

    key = config['service']['key']
    base_url = config['service']['url']

    return key, base_url
