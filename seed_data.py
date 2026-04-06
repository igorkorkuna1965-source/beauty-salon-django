"""
Запустіть: python seed_data.py
Заповнює базу даних тестовими майстрами та послугами.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from services.models import Service, Master

MASTERS = [
    {'username': 'olena',    'first_name': 'Олена',    'position': 'Стиліст-колорист',   'bio': 'Майстер з 8-річним досвідом. Спеціалізується на фарбуванні та складних техніках.'},
    {'username': 'maria',    'first_name': 'Марія',    'position': 'Нейл-майстер',        'bio': 'Сертифікований майстер манікюру та педикюру. Любить складні дизайни та nail-art.'},
    {'username': 'anna',     'first_name': 'Анна',     'position': 'Майстер брів та вій', 'bio': 'Перфекціоніст у роботі з бровами. Кожен клієнт отримує ідеально виписані форми.'},
    {'username': 'kateryna', 'first_name': 'Катерина', 'position': 'Майстер масажу',      'bio': 'Дипломований масажист із спеціалізацією в антицелюлітному та лімфодренажному масажі.'},
]

SERVICES = [
    {'name': 'Стрижка та укладка',            'price': 350, 'desc': 'Професійна стрижка та укладка волосся від провідних стилістів.'},
    {'name': 'Фарбування волосся',             'price': 900, 'desc': 'Складні техніки фарбування: омбре, балаяж, хайлайтинг та однотонне фарбування.'},
    {'name': 'Манікюр та педикюр',             'price': 450, 'desc': 'Класичний та апаратний манікюр і педикюр із гель-лаком.'},
    {'name': 'Оформлення брів та ламінування', 'price': 380, 'desc': 'Моделювання форми брів, ламінування та фарбування хною.'},
    {'name': 'Нарощування вій',                'price': 550, 'desc': 'Класичне, 2D, 3D та голлівудське нарощування вій.'},
    {'name': 'Масаж обличчя та тіла',          'price': 700, 'desc': 'Розслаблювальний та лікувальний масаж для обличчя й тіла.'},
]

print('🌱 Заповнення бази даних...')

masters_created = []
for m in MASTERS:
    user, created = User.objects.get_or_create(username=m['username'])
    if created:
        user.set_password('master123')
        user.first_name = m['first_name']
        user.save()
        print(f'   ✓ Користувач {m["username"]} створений')
    else:
        print(f'   · Користувач {m["username"]} вже існує')

    master, _ = Master.objects.get_or_create(
        user=user,
        defaults={'name': m['first_name'], 'position': m['position'], 'bio': m['bio'], 'is_active': True}
    )
    masters_created.append(master)

services_created = []
for s in SERVICES:
    service, _ = Service.objects.get_or_create(
        name=s['name'],
        defaults={'price': s['price'], 'description': s['desc'], 'is_active': True}
    )
    services_created.append(service)
    print(f'   ✓ Послуга: {s["name"]}')

# Link masters to services
for i, master in enumerate(masters_created):
    assigned = services_created[i:i+3] if i+3 <= len(services_created) else services_created[i:]
    for s in assigned:
        master.services.add(s)

# Django admin superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@luxecharme.com', 'admin123')
    print('   ✓ Суперкористувач admin / admin123')

print('\n✅ Готово! Дані заповнено.')
print('\nКредентіали:')
print('  Django admin: /admin/  →  admin / admin123')
print('  Майстри:      olena / maria / anna / kateryna  →  пароль: master123')
