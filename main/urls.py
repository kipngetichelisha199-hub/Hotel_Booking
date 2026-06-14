from django.urls import path
from . import views
from .views import HouseListView, HouseDetailView, book_house

urlpatterns = [
    path('', views.landing, name='landing'),  
    path('houses/', HouseListView.as_view(), name='house_list'), 
    path('house/<int:pk>/', HouseDetailView.as_view(), name='house_detail'),
    path('bookings/', views.bookings, name='booking'),
    path('contacts/', views.contacts, name='contacts'),
    path('book/<int:pk>/', book_house, name='book_house'),
]