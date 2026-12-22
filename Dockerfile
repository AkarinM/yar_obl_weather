FROM python:3.15.3-slim-trixie

RUN mkdir /app

COPY requirements.txt /app/
COPY .ini /app/
COPY app.py /app/
COPY forms.py /app/
COPY init_conf.py /app/
COPY service.py /app/

RUN python -m pip install -r /app/requirements.txt