from .models import Account

from rest_framework import serializers

""" Валидаторы """

def is_account_exist_by_id(account_id) -> None:
    """ Проверяет существование(не softly deleted) пользователя
    Путём простой попытки получить пользователя по id """
    try:
        Account.objects.get(id=account_id, is_active=True)
    except:
        raise serializers.ValidationError({"msg": "Account with such id doesn't exist"})


def check_user_authentication(user) -> None:
    """ Проверяет не является ли user переданный как аргумент - None 
        -------------------------------------------------------------
        Используется для проверки аутентификации 
        через встроенный django.contrib.auth.authenticate() """
    if user is None:
        raise serializers.ValidationError(
            {
                'msg': "User with this email and password was not found."
            }
        )
