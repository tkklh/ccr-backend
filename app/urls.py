from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from app.views import RequestViewSet

router = DefaultRouter()
router.register(r'requests', RequestViewSet, basename='request')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
