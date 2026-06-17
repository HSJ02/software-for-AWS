import requests
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ReservationForm
from .models import Reservation

def home(request):
    return render(request, 'ride/home.html')


def detail(request):
    return render(request, 'ride/detail.html')


def reservation(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)

        if form.is_valid():
            reservation = form.save()
            return redirect('ride:reservation_done', reservation_id=reservation.id)
    else:
        form = ReservationForm()

    return render(request, 'ride/reservation_form.html', {'form': form})


def reservation_done(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)

    toss_payment_url = '#' # 실제 토스 결제 링크

    return render(request, 'ride/reservation_done.html', {
        'reservation': reservation,
        'toss_payment_url': toss_payment_url,
    })

def payment_success(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)

    payment_key = request.GET.get('paymentKey')
    order_id = request.GET.get('orderId')
    amount = request.GET.get('amount')

    reservation.payment_status = '결제 완료'
    reservation.status = '예약 확정'
    reservation.save()

    zapier_webhook_url = "https://hooks.zapier.com/hooks/catch/27933056/43rm9yb/"

    zapier_data = {
        'reservation_code': reservation.reservation_code,
        'name': reservation.name,
        'phone': reservation.phone,
        'ride_date': str(reservation.ride_date),
        'ride_time': str(reservation.ride_time),
        'location': reservation.location,
        'message': reservation.message,
        'status': reservation.status,
        'payment_status': reservation.payment_status,
        'payment_key': payment_key,
        'order_id': order_id,
        'amount': amount,
    }

    try:
        requests.post(zapier_webhook_url, json=zapier_data, timeout=5)
    except requests.RequestException as e:
        print("Zapier 전송 실패:", e)

    return render(request, 'ride/payment_success.html', {
        'reservation': reservation,
        'payment_key': payment_key,
        'order_id': order_id,
        'amount': amount,
    })


def payment_fail(request, reservation_id):
    reservation = get_object_or_404(Reservation, id=reservation_id)

    return render(request, 'ride/payment_fail.html', {
        'reservation': reservation,
    })

def home_en(request):
    return render(request, 'ride/home_en.html')


def home_zh(request):
    return render(request, 'ride/home_zh.html')


def detail_en(request):
    return render(request, 'ride/detail_en.html')


def detail_zh(request):
    return render(request, 'ride/detail_zh.html')

def reservation_en(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)

        if form.is_valid():
            if request.POST.get('privacy_agree') != 'on':
                form.add_error(None, 'You must agree to the privacy policy to continue.')
            else:
                reservation = form.save()
                return redirect('ride:reservation_done', reservation_id=reservation.id)
    else:
        form = ReservationForm()

    return render(request, 'ride/reservation_form_en.html', {'form': form})


def reservation_zh(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)

        if form.is_valid():
            if request.POST.get('privacy_agree') != 'on':
                form.add_error(None, '请同意个人信息收集及使用条款后继续预约。')
            else:
                reservation = form.save()
                return redirect('ride:reservation_done', reservation_id=reservation.id)
    else:
        form = ReservationForm()

    return render(request, 'ride/reservation_form_zh.html', {'form': form})