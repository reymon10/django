FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

WORKDIR /app/bank

RUN python manage.py collectstatic --noinput

EXPOSE 8000

RUN python manage.py collectstatic --noinput || true
CMD ["gunicorn", "bank.wsgi:application", "--bind", "0.0.0.0:8000"]
