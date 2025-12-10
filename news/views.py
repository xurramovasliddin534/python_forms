from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import NewsModel
from django.urls import reverse_lazy
from .forms import Newsform
class NewsViews(ListView):
    model = NewsModel
    template_name = 'index.html'
    context_object_name = 'news'
    ordering = ['-id']

class NewsCreateView(CreateView):

    model = NewsModel
    form_class = Newsform
    template_name ='create_news.html'
    success_url = reverse_lazy('home') # from saqlangandan keyin qaysi URL ga redirect bo'ladi
