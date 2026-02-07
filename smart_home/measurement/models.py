"""
Модели приложения measurement: датчики и измерения температуры.

Датчик (Sensor) — программируемое устройство с названием и описанием.
Измерение (Measurement) — одно показание температуры с привязкой к датчику и времени;
опционально может содержать снимок (доп. задание).
"""
from django.db import models


class Sensor(models.Model):
    """
    Датчик температуры.

    Атрибуты:
        name: название датчика (например, «ESP32»).
        description: необязательное описание места установки (например, «спальня», «кухня»).
    """
    name = models.CharField(max_length=100, verbose_name='Название')
    description = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name='Описание'
    )

    class Meta:
        verbose_name = 'Датчик'
        verbose_name_plural = 'Датчики'

    def __str__(self) -> str:
        return self.name


class Measurement(models.Model):
    """
    Измерение температуры с привязкой к датчику.

    Атрибуты:
        sensor: ссылка на датчик.
        temperature: значение температуры в °C.
        created_at: дата и время измерения (проставляется автоматически при создании).
        image: необязательное изображение (снимок с датчика); для старых датчиков не используется.
    """
    sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name='measurements',
        verbose_name='Датчик'
    )
    temperature = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        verbose_name='Температура'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время измерения'
    )
    image = models.ImageField(
        upload_to='measurements/',
        blank=True,
        null=True,
        verbose_name='Изображение'
    )

    class Meta:
        verbose_name = 'Измерение'
        verbose_name_plural = 'Измерения'

    def __str__(self) -> str:
        return f'{self.sensor.name}: {self.temperature}°C ({self.created_at})'
