from flask import Flask
from forms import LocationForm
from service.service import get_current_weather

app = Flask(__name__)


@app.route('/weather/', methods=['POST'])
def get_weather():
    form = LocationForm()

    if form.validate_on_submit():
        location = form.location.data

        data = get_current_weather(location)

        return data
    else:
        return form.errors


if __name__ == '__main__':
    app.config['DEBUG'] = True
    app.config['WTF_CSRF_ENABLED'] = False

    app.run()
