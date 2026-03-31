from django.urls import path
from . import views

urlpatterns = [
    path('customers', views.customer_list, name='customer_list'),
    path('customers/<str:identification>/', views.customer_detail, name='customer_detail'),
    path('customers/create/', views.customer_create, name='customer_create'),
    path('customers/<str:identification>/edit/', views.customer_edit, name='customer_edit'),
]