from django.contrib import admin
from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = (
        'reservation_code',
        'name',
        'phone',
        'ride_date',
        'ride_time',
        'status',
        'payment_status',
        'created_at',
    )

    list_filter = (
        'status',
        'payment_status',
        'ride_date',
    )

    search_fields = (
        'reservation_code',
        'name',
        'phone',
        'location',
    )

    readonly_fields = (
        'reservation_code',
        'created_at',
    )