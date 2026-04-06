from django.urls import path
from . import views

urlpatterns = [
    path('', views.services_list, name='services'),
    path('<int:pk>/', views.service_detail, name='service_detail'),
    path('booking/', views.booking_create, name='booking'),
    path('booking/success/', views.booking_success, name='booking_success'),
    path('masters/', views.masters_list, name='masters'),
    path('masters/<int:pk>/', views.master_detail, name='master_detail'),
    path('schedule/', views.schedule_view, name='schedule'),
    path('master-dashboard/', views.master_dashboard, name='master_dashboard'),
    path('change-status/', views.change_status, name='change_status'),
    path('about/', views.about, name='about'),
    # AJAX
    path('ajax/load-masters/', views.load_masters, name='ajax_load_masters'),
    path('ajax/load-booked-times/', views.load_booked_times, name='load_booked_times'),
    path('ajax/load-services/', views.load_services_by_master, name='load_services_by_master'),
    path('ajax/book-time/', views.book_time_ajax, name='ajax_book_time'),
]
