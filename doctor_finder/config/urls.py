from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from doctors.views import DoctorViewSet

router = DefaultRouter()
router.register('doctors', DoctorViewSet, basename='doctor')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
