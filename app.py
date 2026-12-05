import logging
import time

from flask import Flask
from forms import LocationForm
from service import get_current_weather

app = Flask(__name__)

logger = logging.getLogger('app')
handler = logging.FileHandler('app.log')
formatter = logging.Formatter(fmt='%(name)s|%(levelname)s|%(message)s: %(asctime)s', datefmt=time.strftime('%Y-%m-%d %H:%M:%S'))
handler.setFormatter(formatter)
logger.setLevel('DEBUG')
logger.addHandler(handler)


@app.route('/weather/', methods=['POST'])
def get_weather():
    form = LocationForm()

    if form.validate_on_submit():
        location = form.location.data

        logger.debug(f'get_weather form data: {form.location.data}')

        data = get_current_weather(location)

        logger.debug(f'get_weather return data: {data}')

        return data
    else:
        return form.errors


if __name__ == '__main__':
    app.config['DEBUG'] = True
    app.config['WTF_CSRF_ENABLED'] = False

    logger.debug('App is up!')

    app.run()


