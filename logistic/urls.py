from . import views
from django.urls import path

urlpatterns = [
    path('logistic/', views.logistic, name='logistic'),
    path('add_logistic/', views.add_logistic, name='add_logistic'),
    path('edit_logistic/<int:logistic_id>/', views.edit_logistic, name='edit_logistic'),
    path('delete_logistic/<int:id>/', views.delete_logistic, name='delete_logistic'),
]