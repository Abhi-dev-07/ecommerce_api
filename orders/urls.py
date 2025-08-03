# orders/urls.py
from django.urls import path
from .views import OrderViewSet  # Adjust to match your views

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'', OrderViewSet, basename='orders')

urlpatterns = router.urls
