from django.contrib import admin
from django.utils.html import format_html
from .models import Service, Master, Booking, Gallery

admin.site.site_header = 'Luxe Charme — Адміністрування'
admin.site.site_title = 'Luxe Charme'
admin.site.index_title = 'Панель управління'


class GalleryInline(admin.TabularInline):
    model = Gallery
    extra = 3
    max_num = 15
    fields = ['image', 'title']


class ServiceInline(admin.TabularInline):
    model = Service.masters.through
    extra = 1
    verbose_name = 'Послуга'
    verbose_name_plural = 'Послуги майстра'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'service', 'master', 'date', 'time', 'colored_status', 'created_at')
    list_filter = ('status', 'date', 'master', 'service')
    search_fields = ('name', 'phone')
    ordering = ('-date', '-time')
    date_hierarchy = 'date'
    list_per_page = 25
    readonly_fields = ('created_at',)

    fieldsets = (
        ('Клієнт', {
            'fields': ('name', 'phone')
        }),
        ('Запис', {
            'fields': ('service', 'master', 'date', 'time', 'status')
        }),
        ('Системна інформація', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def colored_status(self, obj):
        color_map = {
            'new': '#3b82f6',
            'confirmed': '#f59e0b',
            'done': '#10b981',
            'canceled': '#ef4444',
        }
        label_map = {
            'new': 'Новий',
            'confirmed': 'Підтверджено',
            'done': 'Виконано',
            'canceled': 'Скасовано',
        }
        color = color_map.get(obj.status, '#6b7280')
        label = label_map.get(obj.status, obj.status)
        return format_html(
            '<span style="background:{};color:#fff;padding:3px 10px;border-radius:12px;font-size:12px;font-weight:600;">{}</span>',
            color, label
        )
    colored_status.short_description = 'Статус'


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'service_image', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)
    filter_horizontal = ('masters',)
    inlines = [GalleryInline]
    readonly_fields = ('created_at',)

    fieldsets = (
        ('Основна інформація', {
            'fields': ('name', 'description', 'price', 'image', 'is_active')
        }),
        ('Майстри', {
            'fields': ('masters',)
        }),
        ('Системна інформація', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def service_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:50px;height:50px;object-fit:cover;border-radius:6px;">', obj.image.url)
        return '—'
    service_image.short_description = 'Фото'


@admin.register(Master)
class MasterAdmin(admin.ModelAdmin):
    list_display = ('master_photo', 'name', 'position', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'position')

    fieldsets = (
        ('Особисті дані', {
            'fields': ('user', 'name', 'position', 'bio', 'photo', 'is_active')
        }),
    )

    def master_photo(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="width:40px;height:40px;object-fit:cover;border-radius:50%;">', obj.photo.url)
        return '👤'
    master_photo.short_description = ''


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('id', 'service', 'gallery_image', 'title')
    list_filter = ('service',)

    def gallery_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:60px;height:60px;object-fit:cover;border-radius:6px;">', obj.image.url)
        return '—'
    gallery_image.short_description = 'Фото'
