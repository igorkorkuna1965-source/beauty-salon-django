import re
from django import forms
from .models import Booking, Service, Master
from datetime import date
from django.core.exceptions import ValidationError


class BookingForm(forms.ModelForm):
    TIME_CHOICES = [
        ('', 'Оберіть час'),
        ('09:00', '09:00'),
        ('10:00', '10:00'),
        ('11:00', '11:00'),
        ('12:00', '12:00'),
        ('13:00', '13:00'),
        ('14:00', '14:00'),
        ('15:00', '15:00'),
        ('16:00', '16:00'),
        ('17:00', '17:00'),
        ('18:00', '18:00'),
        ('19:00', '19:00'),
        ('20:00', '20:00'),
    ]

    class Meta:
        model = Booking
        fields = ['service', 'master', 'name', 'phone', 'date', 'time']

        labels = {
            'service': 'Послуга',
            'master':  'Майстер',
            'name':    "Ваше ім'я",
            'phone':   'Телефон',
            'date':    'Дата',
            'time':    'Час',
        }

        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.Select(choices=[
                ('', 'Оберіть час'),
                ('09:00', '09:00'), ('10:00', '10:00'), ('11:00', '11:00'),
                ('12:00', '12:00'), ('13:00', '13:00'), ('14:00', '14:00'),
                ('15:00', '15:00'), ('16:00', '16:00'), ('17:00', '17:00'),
                ('18:00', '18:00'), ('19:00', '19:00'), ('20:00', '20:00'),
            ]),
            'phone': forms.TextInput(attrs={
                'placeholder': '+38(0__) ___-__-__',
                'maxlength': '18',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['service'].queryset = Service.objects.filter(is_active=True)
        self.fields['master'].queryset = Master.objects.filter(is_active=True)

    def clean_date(self):
        booking_date = self.cleaned_data['date']
        if booking_date < date.today():
            raise ValidationError('Не можна бронювати минулу дату.')
        return booking_date

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        digits = re.sub(r'\D', '', phone)
        # Приймаємо 10 цифр (0671234567) або 12 (380671234567)
        if len(digits) == 12 and digits.startswith('38'):
            digits = digits[2:]
        if len(digits) != 10 or not digits.startswith('0'):
            raise ValidationError('Введіть коректний номер: +38(0__) ___-__-__')
        return phone
