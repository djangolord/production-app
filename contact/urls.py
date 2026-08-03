from django.urls import path
from contact import views

urlpatterns = [
    path('contact/', views.contact, name='contact'),
    path('add_contact/', views.add_contact, name='add_contact'),
    path('delete_contact/<int:id>/', views.delete_contact, name='delete_contact'),
    path('edit_contact/<int:contact_id>/', views.edit_contact, name='edit_contact'),
]