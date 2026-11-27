from django.urls import path
from . import views

app_name = 'reservations'

urlpatterns = [
    path('', views.my_reservations, name='my_reservations'),
    path('reserve/<int:book_id>/', views.reserve_book, name='reserve_book'),
    path('cancel/<int:pk>/', views.cancel_reservation, name='cancel_reservation'),
]