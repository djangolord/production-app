from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views


urlpatterns= [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('rider_details/', views.rider_details, name='rider_details'),
    path('add_rider_details/', views.add_rider_details, name='add_rider_details'),
    path('edit_rider_details/<int:rider_details_id>/', views.edit_rider_details, name='edit_rider_details'),
    path('delete_rider_details/<int:id>/', views.delete_rider_details, name='delete_rider_details'),
    path('logout/', views.logout, name='logout'),
]
