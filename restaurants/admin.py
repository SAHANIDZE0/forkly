from django.contrib import admin
from .models import Cuisine, Restaurant, Review


@admin.register(Cuisine)
class CuisineAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine', 'price_level', 'author', 'created_at')
    list_filter = ('cuisine', 'price_level')
    search_fields = ('name', 'address')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('restaurant', 'author', 'rating', 'created_at')
    list_filter = ('rating',)