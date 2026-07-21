from django.contrib import admin
from .models import Organ

@admin.register(Organ)
class OrganAdmin(admin.ModelAdmin):
    # Столбцы, которые будут видны в списке всех органов
    list_display = ('name_ru', 'name_en', 'name_uz', 'system', 'latin_name', 'author', 'is_approved')
    
    # Фильтры в правой панели (по системе и статусу одобрения)
    list_filter = ('system', 'is_approved')
    
    # Поиск по всем названиям
    search_fields = ('name_ru', 'name_en', 'name_uz', 'latin_name')
    
    # Возможность быстро одобрять органы галочкой прямо из списка
    list_editable = ('is_approved',)

    # Удобная группировка полей при редактировании/просмотре органа
    fieldsets = (
        ('Основная информация', {
            'fields': ('system', 'latin_name', 'author', 'is_approved')
        }),
        ('Названия (3 языка)', {
            'fields': ('name_ru', 'name_en', 'name_uz')
        }),
        ('Описания (3 языка)', {
            'fields': ('description_ru', 'description_en', 'description_uz')
        }),
        ('Интересные факты (3 языка)', {
            'fields': ('fact_ru', 'fact_en', 'fact_uz')
        }),
        ('Изображения', {
            'fields': ('image', 'image2', 'image3')
        }),
    )