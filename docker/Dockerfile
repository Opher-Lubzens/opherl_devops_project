FROM python:3.12
WORKDIR /app
ADD  hello_world_flask.py /app
EXPOSE 5000/tcp
RUN pip install --no-cache-dir flask
RUN pip install --no-cache-dir SQLAlchemy
CMD ["python3","hello_world_flask.py"]
