from django.db import models
class SiteSettings(models.Model):
    hero_bg = models.ImageField(
        'Фон Hero-секції (головна)',
        upload_to='backgrounds/', blank=True, null=True
    )
    why_us_bg = models.ImageField(
        'Фон блоку "Переваги Luxe Charme"',
        upload_to='backgrounds/', blank=True, null=True
    )
    approach_bg = models.ImageField(
        'Фон блоку "Наш підхід"',
        upload_to='backgrounds/', blank=True, null=True
    )
    schedule_bg = models.ImageField(
        'Фон сторінки "Розклад майстрів"',
        upload_to='backgrounds/', blank=True, null=True
    )
    class Meta:
        verbose_name = 'Налаштування сайту'
        verbose_name_plural = 'Налаштування сайту'
    def __str__(self):
        return 'Налаштування сайту'
    def save(self, *args, **kwargs):
        self.pk = 1  # Singleton — тільки один запис
        super().save(*args, **kwargs)
    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj