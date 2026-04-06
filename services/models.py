from django.db import models
from django.contrib.auth.models import User


class Master(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, null=True, blank=True
    )
    name = models.CharField('Ім\'я', max_length=200)
    position = models.CharField('Посада', max_length=200, blank=True)
    bio = models.TextField('Біографія', blank=True)
    photo = models.ImageField('Фото', upload_to='masters/', blank=True, null=True)
    is_active = models.BooleanField('Активний', default=True)

    class Meta:
        verbose_name = 'Майстер'
        verbose_name_plural = 'Майстри'
        ordering = ['name']

    def __str__(self):
        return self.name


class Service(models.Model):
    name = models.CharField('Назва', max_length=200)
    description = models.TextField('Опис', blank=True)
    price = models.DecimalField('Ціна', max_digits=8, decimal_places=2)
    image = models.ImageField('Зображення', upload_to='services/', blank=True, null=True)
    is_active = models.BooleanField('Активна', default=True)
    masters = models.ManyToManyField(Master, related_name='services', blank=True, verbose_name='Майстри')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Послуга'
        verbose_name_plural = 'Послуги'
        ordering = ['name']

    def __str__(self):
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новий'),
        ('confirmed', 'Підтверджено'),
        ('done', 'Виконано'),
        ('canceled', 'Скасовано'),
    ]

    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='bookings', verbose_name='Послуга')
    master = models.ForeignKey(Master, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Майстер')
    name = models.CharField('Ім\'я клієнта', max_length=200)
    phone = models.CharField('Телефон', max_length=20)
    date = models.DateField('Дата')
    time = models.TimeField('Час')
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Бронювання'
        verbose_name_plural = 'Бронювання'
        unique_together = ('master', 'date', 'time')
        ordering = ['-date', '-time']

    def __str__(self):
        return f'{self.name} — {self.service.name} ({self.date})'


class Gallery(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='gallery', verbose_name='Послуга')
    image = models.ImageField('Зображення', upload_to='gallery/')
    title = models.CharField('Заголовок', max_length=255, blank=True)

    class Meta:
        verbose_name = 'Фото'
        verbose_name_plural = 'Галерея'

    def __str__(self):
        return self.title or f'Фото {self.id}'
