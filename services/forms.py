import re
from django import forms
from .models import Booking, Service, Master
from datetime import date, datetime
from django.core.exceptions import ValidationError
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['service', 'master', 'name', 'phone', 'date', 'time']
        labels = {
            'service': 'Послуга',
            'master': 'Майстер',
            'name': "Ваше ім'я",
            'phone': 'Телефон',
            'date': 'Дата',
            'time': 'Час',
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
        if len(digits) == 12 and digits.startswith('38'):
            digits = digits[2:]
        if len(digits) != 10 or not digits.startswith('0'):
            raise ValidationError('Введіть коректний номер: +38(0__) ___-__-__')
        return phone
    def clean(self):
        cleaned_data = super().clean()
        booking_date = cleaned_data.get('date')
        booking_time = cleaned_data.get('time')
        if booking_date and booking_time:
            if booking_date == date.today():
                now = datetime.now().time()
                # booking_time може бути time-об'єктом або рядком "HH:MM"
                if hasattr(booking_time, 'hour'):
                    bt = booking_time
                else:
                    try:
                        bt = datetime.strptime(str(booking_time), '%H:%M').time()
                    except ValueError:
                        bt = None
                if bt and bt <= now:
                    self.add_error('time', 'Обраний час вже минув. Оберіть пізніший час.')
        return cleaned_data