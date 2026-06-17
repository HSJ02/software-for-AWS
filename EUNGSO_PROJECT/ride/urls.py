from django.urls import path
from . import views

app_name = 'ride'

urlpatterns = [
    path('', views.home, name='home'),
    path('detail/', views.detail, name='detail'),
    path('reservation/', views.reservation, name='reservation'),
    path('reservation/done/<int:reservation_id>/', views.reservation_done, name='reservation_done'),

    path('payment/success/<int:reservation_id>/', views.payment_success, name='payment_success'),
    path('payment/fail/<int:reservation_id>/', views.payment_fail, name='payment_fail'),
    path('en/', views.home_en, name='home_en'),
    path('zh/', views.home_zh, name='home_zh'),

    path('en/detail/', views.detail_en, name='detail_en'),
    path('zh/detail/', views.detail_zh, name='detail_zh'),
    path('en/reservation/', views.reservation_en, name='reservation_en'),
    path('zh/reservation/', views.reservation_zh, name='reservation_zh'),
]