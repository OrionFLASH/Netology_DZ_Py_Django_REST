"""
Сериализаторы для API датчиков и измерений.

Используются:
- SensorSerializer — краткий список датчиков (id, name, description).
- SensorDetailSerializer — полная информация по датчику со списком измерений (вложенный сериализатор).
- MeasurementSerializer — для отображения измерения (temperature, created_at, image) и для создания.
"""
from rest_framework import serializers
from .models import Sensor, Measurement


class MeasurementSerializer(serializers.ModelSerializer):
    """
    Сериализатор измерения температуры.

    Используется для вывода в списке измерений по датчику и для приёма данных
    при создании нового измерения (POST /api/measurements/).
    temperature при выводе приводится к числу (float), как в примере ТЗ.
    """
    temperature = serializers.DecimalField(
        max_digits=4,
        decimal_places=1,
        coerce_to_string=False,
    )

    class Meta:
        model = Measurement
        fields = ['temperature', 'created_at', 'image']


class SensorSerializer(serializers.ModelSerializer):
    """
    Краткий сериализатор датчика для списка (GET /api/sensors/).

    Возвращает id, name, description без списка измерений.
    """
    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description']


class SensorDetailSerializer(serializers.ModelSerializer):
    """
    Детальный сериализатор датчика с вложенным списком измерений.

    Используется для GET /api/sensors/<id>/: возвращает id, name, description
    и measurements — список объектов с temperature, created_at, image.
    """
    measurements = MeasurementSerializer(read_only=True, many=True)

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'measurements']


class MeasurementCreateSerializer(serializers.ModelSerializer):
    """
    Сериализатор для создания измерения (POST /api/measurements/).

    Принимает sensor (id датчика) и temperature; image опционален.
    """
    class Meta:
        model = Measurement
        fields = ['sensor', 'temperature', 'image']
