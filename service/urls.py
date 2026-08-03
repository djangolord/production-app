from django.urls import path
from . import views



urlpatterns = [
    path('service/', views.service, name='service'),
    path('add_service/', views.add_service, name='add_service'),
    path('edit_service/<int:service_id>/', views.edit_service, name='edit_service'),
    path('delete_service/<int:id>/', views.delete_service, name='delete_service'),
]