import configparser


def get_config():
    config = configparser.ConfigParser()
    config.read('.ini')
    config.sections()

    key = config['service']['key']
    base_url = config['service']['url']

    return key, base_url
