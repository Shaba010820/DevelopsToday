from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter
from cats.views import SpyCatViewSet
from missions.views import MissionViewSet

router = DefaultRouter()
router.register(r'cats', SpyCatViewSet, basename='cats')
router.register(r'missions', MissionViewSet, basename='missions')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    # drf_spectacular
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]