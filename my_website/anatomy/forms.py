from django import forms
from .models import Organ

class OrganAddForm(forms.ModelForm):
    class Meta:
        model = Organ
        fields = [
            'system', 
            'name_ru', 'name_en', 'name_uz', 'latin_name',
            'description_ru', 'description_en', 'description_uz',
            'fact_ru', 'fact_en', 'fact_uz',
            'image', 'image2', 'image3'
        ]
        widgets = {
            'system': forms.Select(attrs={'class': 'form-control'}),
            'name_ru': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Напишите название органа на русском языке.'}),
            'name_en': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Напишите название органа на английском языке.'}),
            'name_uz': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Напишите название органа на узбекском языке.'}),
            'latin_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Напишите название органа на латинском языке.'}),
            
            # Поля описаний
            'description_ru': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Напишите описание органа на русском языке.'}),
            'description_en': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Напишите описание органа на английском языке.'}),
            'description_uz': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Напишите описание органа на узбекском языке.'}),
            
            # Поля фактов
            'fact_ru': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Напишите интересный факт на русском языке.'}),
            'fact_en': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Напишите интересный факт на английском языке.'}),
            'fact_uz': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Напишите интересный факт на узбекском языке.'}),
        }