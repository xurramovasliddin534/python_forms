from django import forms
from .models import NewsModel


class Newsform (forms. ModelForm):
    class  Meta:
       model =NewsModel
       fields = ['title','text','rasm']