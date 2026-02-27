from django.urls import path
from devopsapp import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/health/', views.health, name='health'),
    path('api/metrics/', views.metrics, name='metrics'),
    path('api/sysinfo/', views.sysinfo, name='sysinfo'),
    path('api/config/', views.config, name='config'),
]
