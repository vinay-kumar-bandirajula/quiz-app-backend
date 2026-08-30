FROM tiangolo/uvicorn-gunicorn-fastapi:python3.8

WORKDIR /app
RUN apt-get update 
COPY ./requirements.txt /app/requirements.txt
USER root
RUN pip install -r /app/requirements.txt \
&& rm -rf /root/.cache/pip

COPY . /app

CMD [ "uvicorn", "main:app", "--reload", "--host", "0.0.0.0"]
