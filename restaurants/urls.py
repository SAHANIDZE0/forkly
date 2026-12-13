from django.urls import path
from . import views

app_name = 'restaurants'

urlpatterns = [
    path('', views.home, name='home'),
    path('restaurants/', views.RestaurantListView.as_view(), name='list'),
    path('restaurants/add/', views.RestaurantCreateView.as_view(), name='create'),
    path('restaurants/<int:pk>/', views.RestaurantDetailView.as_view(), name='detail'),
    path('restaurants/<int:pk>/edit/', views.RestaurantUpdateView.as_view(), name='update'),
    path('restaurants/<int:pk>/delete/', views.RestaurantDeleteView.as_view(), name='delete'),
    path('restaurants/<int:restaurant_pk>/review/add/', views.ReviewCreateView.as_view(), name='review_create'),
    path('reviews/<int:pk>/edit/', views.ReviewUpdateView.as_view(), name='review_update'),
    path('reviews/<int:pk>/delete/', views.ReviewDeleteView.as_view(), name='review_delete'),
]