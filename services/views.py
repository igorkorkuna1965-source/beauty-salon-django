from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Service, Master, Booking
from .forms import BookingForm
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from datetime import date
from core.models import SiteSettings
def services_list(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'frontend/pages/services.html', {'services': services})
def service_detail(request, pk):
    service = get_object_or_404(Service, pk=pk, is_active=True)
    gallery = service.gallery.all()
    masters = service.masters.filter(is_active=True)
    return render(request, 'frontend/pages/service_detail.html', {
        'service': service,
        'gallery': gallery,
        'masters': masters,
    })
def booking_create(request):
    initial_data = {}
    locked_fields = []
    service_id = request.GET.get('service')
    master_id = request.GET.get('master')
    booking_date = request.GET.get('date')
    booking_time = request.GET.get('time')
    # Стартові queryset-и — всі активні
    master_qs = Master.objects.filter(is_active=True)
    service_qs = Service.objects.filter(is_active=True)
    if service_id:
        try:
            Service.objects.get(id=service_id, is_active=True)
            initial_data['service'] = int(service_id)
            locked_fields.append('service')
            # Фільтруємо майстрів: тільки ті, хто виконує цю послугу
            master_qs = Master.objects.filter(services__id=service_id, is_active=True)
        except (Service.DoesNotExist, ValueError):
            pass
    if master_id:
        try:
            Master.objects.get(id=master_id, is_active=True)
            initial_data['master'] = int(master_id)
            locked_fields.append('master')
            # Фільтруємо послуги: тільки ті, що виконує цей майстер
            service_qs = Service.objects.filter(masters__id=master_id, is_active=True)
        except (Master.DoesNotExist, ValueError):
            pass
    if booking_date:
        initial_data['date'] = booking_date
        locked_fields.append('date')
    if booking_time:
        initial_data['time'] = booking_time
        locked_fields.append('time')
    if request.method == 'POST':
        form = BookingForm(request.POST)
        form.fields['master'].queryset = master_qs
        form.fields['service'].queryset = service_qs
        if form.is_valid():
            master = form.cleaned_data.get('master')
            bdate = form.cleaned_data.get('date')
            btime = form.cleaned_data.get('time')
            # Перевірка на зайнятий час
            if master and bdate and btime:
                if Booking.objects.filter(master=master, date=bdate, time=btime).exists():
                    return JsonResponse({
                        'success': False,
                        'errors': {'time': ['Цей час вже зайнятий. Оберіть інший.']}
                    })
            form.save()
            return JsonResponse({'success': True})
        return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = BookingForm(initial=initial_data)
        form.fields['master'].queryset = master_qs
        form.fields['service'].queryset = service_qs
    # Позначаємо заблоковані поля
    for field in locked_fields:
        if field in form.fields:
            form.fields[field].widget.attrs['disabled'] = True
    return render(request, 'frontend/pages/booking.html', {
        'form': form,
        'locked_fields': locked_fields,
    })
def booking_success(request):
    return render(request, 'frontend/pages/booking_success.html')
def masters_list(request):
    masters = Master.objects.filter(is_active=True)
    return render(request, 'frontend/pages/masters.html', {'masters': masters})
def master_detail(request, pk):
    master = get_object_or_404(Master, pk=pk)
    master_services = master.services.filter(is_active=True)
    return render(request, 'frontend/pages/master_detail.html', {
        'master': master,
        'master_services': master_services,
    })
def schedule_view(request):
    masters = Master.objects.filter(is_active=True)
    site_settings = SiteSettings.get_solo()
    return render(request, 'frontend/pages/schedule.html', {
        'masters': masters,
        'site_settings': site_settings,
    })
@login_required
def master_dashboard(request):
    try:
        current_master = Master.objects.get(user=request.user)
    except Master.DoesNotExist:
        return redirect('home')
    selected_date = request.GET.get('date')
    bookings = []
    if selected_date:
        bookings = Booking.objects.filter(
            master=current_master, date=selected_date
        ).order_by('time').select_related('service')
    today = date.today().isoformat()
    today_count = Booking.objects.filter(master=current_master, date=today).count()
    stats = {
        'today': today_count,
        'new': Booking.objects.filter(master=current_master, status='new').count(),
        'confirmed': Booking.objects.filter(master=current_master, status='confirmed').count(),
        'done': Booking.objects.filter(master=current_master, status='done').count(),
    }
    return render(request, 'frontend/pages/master_dashboard.html', {
        'current_master': current_master,
        'bookings': bookings,
        'selected_date': selected_date,
        'stats': stats,
    })
@require_POST
def change_status(request):
    booking_id = request.POST.get('id')
    new_status = request.POST.get('status')
    VALID_STATUSES = ['new', 'confirmed', 'done', 'canceled']
    if not booking_id or new_status not in VALID_STATUSES:
        return JsonResponse({'success': False, 'error': 'Невірні дані'})
    try:
        booking = Booking.objects.get(pk=booking_id)
    except Booking.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Запис не знайдено'})
    booking.status = new_status
    booking.save()
    return JsonResponse({'success': True})
def about(request):
    total_masters = Master.objects.filter(is_active=True).count()
    total_services = Service.objects.filter(is_active=True).count()
    return render(request, 'frontend/pages/about.html', {
        'total_masters': total_masters,
        'total_services': total_services,
    })
# ── AJAX ──────────────────────────────────────────────────────────────────────
def load_masters(request):
    service_id = request.GET.get('service')
    masters = Master.objects.filter(
        services__id=service_id, is_active=True
    ).values('id', 'name')
    return JsonResponse(list(masters), safe=False)
def load_booked_times(request):
    master_id = request.GET.get('master')
    date_str = request.GET.get('date')
    if not master_id or not date_str:
        return JsonResponse([], safe=False)
    bookings = Booking.objects.filter(master_id=master_id, date=date_str)
    booked = [
        b.time.strftime('%H:%M') if hasattr(b.time, 'strftime') else str(b.time)[:5]
        for b in bookings
    ]
    return JsonResponse(booked, safe=False)
def load_services_by_master(request):
    master_id = request.GET.get('master')
    services = Service.objects.filter(
        masters__id=master_id, is_active=True
    ).values('id', 'name')
    return JsonResponse(list(services), safe=False)
@require_POST
def book_time_ajax(request):
    service_id = request.POST.get('service')
    master_id = request.POST.get('master')
    date_str = request.POST.get('date')
    time_str = request.POST.get('time')
    name = request.POST.get('name')
    phone = request.POST.get('phone')
    if Booking.objects.filter(master_id=master_id, date=date_str, time=time_str).exists():
        return JsonResponse({'success': False, 'error': 'Час вже зайнятий'})
    Booking.objects.create(
        service_id=service_id, master_id=master_id,
        date=date_str, time=time_str, name=name, phone=phone
    )
    return JsonResponse({'success': True})