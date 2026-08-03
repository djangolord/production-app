from . import views
from django.urls import path



urlpatterns = [
    path('customer_details/', views.customer_details, name='customer_details'),
    path('delete_customer_details/<int:id>/', views.delete_customer_details, name='delete_customer_details'),
    path('add_customer_details/', views.add_customer_details, name='add_customer_details'),
    path('edit_customer_details/<int:customer_details_id>/', views.edit_customer_details, name='edit_customer_details')
]