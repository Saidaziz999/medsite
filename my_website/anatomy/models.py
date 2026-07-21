from django.db import models
from django.contrib.auth.models import User

class Organ(models.Model):
    # Категории систем для фильтров на сайте
    SYSTEM_CHOICES = [
        ('digestive', 'Пищеварительная'),
        ('respiratory', 'Дыхательная'),
        ('cardio', 'Сердечно-сосудистая'),
        ('urinary', 'Мочевыделительная'),
        ('nervous', 'Нервная'),
        ('endocrine', 'Эндокринная'),
        ('musculoskeletal', 'Опорно-двигательная'),
        ('integumentary', 'Покровная'),
        ('lymphatic', 'Лимфатическая и иммунная'),
        ('reproductive', 'Репродуктивная'),
    ]

    # Системная категория
    system = models.CharField(max_length=50, choices=SYSTEM_CHOICES, verbose_name="Система органа")

    # Названия на 3 языках + латынь
    name_ru = models.CharField(max_length=100, verbose_name="Название (RU)")
    name_en = models.CharField(max_length=100, verbose_name="Название (EN)")
    name_uz = models.CharField(max_length=100, verbose_name="Название (UZ)")
    latin_name = models.CharField(max_length=100, verbose_name="Латынь")

    # Описания на 3 языках
    description_ru = models.TextField(verbose_name="Описание (RU)")
    description_en = models.TextField(verbose_name="Описание (EN)")
    description_uz = models.TextField(verbose_name="Описание (UZ)")

    # Интересные факты на 3 языках
    fact_ru = models.TextField(blank=True, null=True, verbose_name="Интересный факт (RU)")
    fact_en = models.TextField(blank=True, null=True, verbose_name="Интересный факт (EN)")
    fact_uz = models.TextField(blank=True, null=True, verbose_name="Интересный факт (UZ)")

    # Картинки (image, image2, image3)
    image = models.ImageField(upload_to='organs/', verbose_name="Фото органа 1")
    image2 = models.ImageField(upload_to='organs/', blank=True, null=True, verbose_name="Фото органа 2")
    image3 = models.ImageField(upload_to='organs/', blank=True, null=True, verbose_name="Фото органа 3")

    # Связь с пользователем и статус модерации
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Автор")
    is_approved = models.BooleanField(default=False, verbose_name="Одобрено администратором")

    def __str__(self):
        status = "Одобрен" if self.is_approved else "На проверке"
        return f"{self.name_ru} ({status})"