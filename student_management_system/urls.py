from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Students API Endpoints
    path('api/', include('students.urls')),
    
    # Token Authentication Endpoint
    path('api/token/', obtain_auth_token, name='api_token'),
    
    # API Documentation (drf-spectacular OpenAPI 3.0 schema and Swagger UI)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
