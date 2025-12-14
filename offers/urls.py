from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('offer/<int:pk>/', views.offer_detail, name='offer_detail'),
    path('offer/add/', views.add_offer, name='add_offer'),
    path('offer/<int:pk>/edit/', views.edit_offer, name='edit_offer'),
    path('offer/<int:pk>/delete/', views.delete_offer, name='delete_offer'),
    path('my-offers/', views.my_offers, name='my_offers'),
    path('how-it-works/', views.how_it_works, name='how_it_works'),
]
