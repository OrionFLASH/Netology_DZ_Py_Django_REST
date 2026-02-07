"""
Обработчики REST API для датчиков и измерений.

Эндпоинты:
- GET/POST /api/sensors/ — список датчиков и создание датчика.
- GET/PATCH/PUT /api/sensors/<id>/ — получение/обновление датчика.
- POST /api/measurements/ — добавление измерения температуры.
"""
from rest_framework import generics
from .models import Sensor, Measurement
from .serializers import (
    SensorSerializer,
    SensorDetailSerializer,
    MeasurementCreateSerializer,
)


class SensorListCreateView(generics.ListCreateAPIView):
    """
    Список датчиков (GET) и создание датчика (POST).

    GET возвращает список с полями id, name, description.
    POST принимает JSON: {"name": "...", "description": "..."}.
    """
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


class SensorRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    """
    Получение одного датчика (GET) и обновление (PATCH/PUT).

    GET возвращает полную информацию: id, name, description и список measurements
    (temperature, created_at, image для каждого измерения).
    PATCH/PUT принимает name и/или description.
    """
    queryset = Sensor.objects.all()
    serializer_class = SensorDetailSerializer


class MeasurementCreateView(generics.CreateAPIView):
    """
    Добавление измерения температуры (POST).

    Принимает JSON: {"sensor": <id>, "temperature": <число>}.
    Опционально: "image" — загрузка файла (multipart) или base64 в зависимости от клиента.
    """
    queryset = Measurement.objects.all()
    serializer_class = MeasurementCreateSerializer
