"""
Корневая маршрутизация проекта.

Подключаются:
- админка Django;
- API заданий через префикс api/ (каждое задание — в своём include).
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Задание «Умный дом» (3.1 DRF intro): датчики и измерения
    path('api/', include('smart_home.measurement.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
