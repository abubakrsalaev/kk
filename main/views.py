from django.shortcuts import render, redirect
from .models import News
from .forms import NewsForm


def home(request):
    news = News.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'news': news})


def add_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            print(form.errors)
    else:
        form = NewsForm()

    return render(request, 'add_news.html', {'form': form})