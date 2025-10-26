from django.contrib import admin

from .models import Account

""" Регистрация моделей во встроенную админ панель django """

admin.site.register(Account)