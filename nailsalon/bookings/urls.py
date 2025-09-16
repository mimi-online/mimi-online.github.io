from django.contrib import admin
from django.urls import path
from bookings import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login, name="login"),
    path("index/", views.index, name="index"),
    path("book/", views.book_service, name="book_service"),
    path("confirmation/<int:booking_id>/", views.booking_confirmation, name="booking_confirmation"),
]
