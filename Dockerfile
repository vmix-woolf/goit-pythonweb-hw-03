FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install flask

EXPOSE 3000

VOLUME ["/app/storage"]

CMD ["python", "app.py"]
