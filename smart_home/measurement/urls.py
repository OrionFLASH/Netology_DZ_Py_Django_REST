"""
Маршруты API приложения measurement (умный дом).

Префикс в корневом urls.py: /api/, поэтому итоговые пути:
- GET, POST  /api/sensors/
- GET, PATCH, PUT  /api/sensors/<id>/
- POST  /api/measurements/
"""
from django.urls import path
from . import views

app_name = 'measurement'

urlpatterns = [
    path('sensors/', views.SensorListCreateView.as_view(), name='sensor-list-create'),
    path('sensors/<int:pk>/', views.SensorRetrieveUpdateView.as_view(), name='sensor-detail'),
    path('measurements/', views.MeasurementCreateView.as_view(), name='measurement-create'),
]
