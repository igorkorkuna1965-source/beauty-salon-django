from django.contrib import admin
from .models import SiteSettings
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Головна сторінка', {
            'fields': ('hero_bg', 'why_us_bg', 'approach_bg'),
            'description': 'Завантажте фото — воно стане фоном відповідного блоку. Залиште порожнім для стандартного темного фону.',
        }),
        ('Розклад', {
            'fields': ('schedule_bg',),
        }),
    )
    def has_add_permission(self, request):
        # Дозволяємо додати лише якщо запис ще не існує
        return not SiteSettings.objects.exists()
    def has_delete_permission(self, request, obj=None):
        return False