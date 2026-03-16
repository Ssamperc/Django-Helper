from django.urls import path
from . import views

app_name = 'pagos'

urlpatterns = [
    path('', views.MisPagosView.as_view(), name='mis_pagos'),
    path('<uuid:pk>/', views.DetallePagoView.as_view(), name='detalle'),
    path('reserva/<uuid:pk>/pagar/', views.PagarReservaView.as_view(), name='pagar'),
]
