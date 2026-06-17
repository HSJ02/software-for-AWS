from django.db import models


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('예약 신청', '예약 신청'),
        ('예약 확인', '예약 확인'),
        ('예약 확정', '예약 확정'),
        ('예약 취소', '예약 취소'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('결제 대기', '결제 대기'),
        ('결제 완료', '결제 완료'),
        ('결제 취소', '결제 취소'),
    ]

    reservation_code = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        null=True,
        editable=False
    )

    name = models.CharField(max_length=30)
    phone = models.CharField(max_length=20)

    ride_date = models.DateField()
    ride_time = models.TimeField()

    location = models.CharField(max_length=100)
    message = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='예약 신청'
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default='결제 대기'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        is_new = self.pk is None

        super().save(*args, **kwargs)

        if is_new and not self.reservation_code:
            self.reservation_code = f'PR-{self.id:06d}'
            super().save(update_fields=['reservation_code'])
    def __str__(self):
        return f'{self.reservation_code} - {self.name}'