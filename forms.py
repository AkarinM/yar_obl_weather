from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import InputRequired


class LocationForm(FlaskForm):
    location = StringField(InputRequired)