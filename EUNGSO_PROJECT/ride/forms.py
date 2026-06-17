from django import forms
from django.utils import timezone
from .models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = [
            'name',
            'phone',
            'ride_date',
            'ride_time',
            'location',
            'message',
        ]

        labels = {
            'name': '이름',
            'phone': '전화번호',
            'ride_date': '희망 날짜',
            'ride_time': '희망 시간',
            'location': '탑승 장소',
            'message': '요청사항',
        }

        widgets = {
            'name': forms.TextInput(attrs={
                'id': 'name',
                'placeholder': '예: 홍길동',
                'autocomplete': 'name',
            }),

            'phone': forms.TextInput(attrs={
                'id': 'phone',
                'placeholder': '예: 010-0000-0000',
                'maxlength': '13',
                'autocomplete': 'tel',
                'inputmode': 'numeric',
            }),

            'ride_date': forms.DateInput(
                attrs={
                    'id': 'ride_date',
                    'type': 'date',
                    'autocomplete': 'off',
                },
                format='%Y-%m-%d'
            ),

            'ride_time': forms.TimeInput(
                attrs={
                    'id': 'ride_time',
                    'type': 'time',
                    'autocomplete': 'off',
                },
                format='%H:%M'
            ),

            'location': forms.TextInput(attrs={
                'id': 'location',
                'placeholder': '예: 전주 객사, 한옥마을',
                'autocomplete': 'off',
            }),

            'message': forms.Textarea(attrs={
                'id': 'message',
                'rows': 4,
                'placeholder': '요청사항이 있다면 입력해주세요.',
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')

        if not name:
            raise forms.ValidationError('이름을 입력해주세요.')

        return name.strip()

    def clean_location(self):
        location = self.cleaned_data.get('location')

        if not location:
            raise forms.ValidationError('탑승 장소를 입력해주세요.')

        return location.strip()

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        if not phone:
            raise forms.ValidationError('전화번호를 입력해주세요.')

        # 숫자만 추출
        only_numbers = phone.replace('-', '').strip()

        if not only_numbers.isdigit():
            raise forms.ValidationError('전화번호는 숫자만 입력해주세요.')

        if len(only_numbers) != 11:
            raise forms.ValidationError('전화번호는 11자리로 입력해주세요.')

        if not only_numbers.startswith('010'):
            raise forms.ValidationError('전화번호는 010으로 시작해야 합니다.')

        # 저장 형식 통일: 010-1234-5678
        formatted_phone = (
            only_numbers[:3] + '-' +
            only_numbers[3:7] + '-' +
            only_numbers[7:]
        )

        return formatted_phone

    def clean_ride_date(self):
        ride_date = self.cleaned_data.get('ride_date')
        today = timezone.localdate()

        if not ride_date:
            raise forms.ValidationError('희망 날짜를 선택해주세요.')

        if ride_date < today:
            raise forms.ValidationError('과거 날짜는 예약할 수 없습니다.')

        return ride_date

    def clean_ride_time(self):
        ride_time = self.cleaned_data.get('ride_time')

        if not ride_time:
            raise forms.ValidationError('희망 시간을 선택해주세요.')

        return ride_time