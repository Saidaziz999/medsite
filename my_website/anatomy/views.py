from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Organ
from .forms import OrganAddForm


def home(request):
    # На главной показываем только те органы, которые одобрил админ
    all_organs = Organ.objects.filter(is_approved=True)
    return render(request, 'anatomy/home.html', {'organs': all_organs})


@login_required
def add_organ(request):
    if request.method == 'POST':
        form = OrganAddForm(request.POST, request.FILES)
        if form.is_valid():
            organ = form.save(commit=False)
            organ.author = request.user
            organ.is_approved = False  # Отправляем на проверку администратору
            organ.save()
            messages.success(request, 'Ваш орган успешно отправлен на проверку администратором!')
            return redirect('home')
    else:
        form = OrganAddForm()
    
    return render(request, 'anatomy/add_organ.html', {'form': form})