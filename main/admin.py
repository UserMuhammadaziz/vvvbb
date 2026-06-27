from django.contrib import admin
from .models import Maqola
from unfold.admin import ModelAdmin  

@admin.register(Maqola)
class MaqolaAdmin(ModelAdmin):
    list_display = ['sarlavha','muallif','matn']

            