from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('platform/<int:platform_id>/', views.platform_detail_view, name='platform-detail'),
]
