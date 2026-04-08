from django.shortcuts import render
from services.models import Service
from .models import SiteSettings
WHY_US = [
    ('✦', 'Преміальний сервіс', 'Індивідуальний підхід до кожного клієнта'),
    ('◈', 'Досвідчені майстри', 'Сертифіковані фахівці з багаторічним досвідом'),
    ('❋', 'Якісні матеріали', 'Лише перевірені бренди та сертифіковані продукти'),
    ('⟡', 'Комфорт та релакс', 'Затишна атмосфера для повного відпочинку'),
]
def home(request):
    services = Service.objects.filter(is_active=True)[:6]
    site_settings = SiteSettings.get_solo()
    return render(request, 'frontend/pages/index.html', {
        'services': services,
        'why_us': WHY_US,
        'site_settings': site_settings,
    })