from django.urls import path
from . import views



urlpatterns = [
    path('pro_details/', views.pro_details, name='pro_details'),
    path('add_pro_details/', views.add_pro_details, name='add_pro_details'),
    path('edit_pro_details/<int:pro_details_id>/', views.edit_pro_details, name='edit_pro_details'),
    path('delete_pro_details/<int:id>/', views.delete_pro_details, name='delete_pro_details'),
]