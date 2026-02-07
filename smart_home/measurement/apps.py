from django.apps import AppConfig


class MeasurementConfig(AppConfig):
    """Конфигурация приложения measurement (датчики и измерения)."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'smart_home.measurement'
    verbose_name = 'Измерения (умный дом)'
