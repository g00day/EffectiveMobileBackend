from django.db import models

import uuid

from django.contrib.auth.models import AbstractUser

import datetime

from django.conf import settings

import jwt


class Account(AbstractUser):
    id = models.UUIDField(primary_key=True, unique=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=40, verbose_name="Имя")
    surname = models.CharField(max_length=40, verbose_name="Фамилия")
    email = models.EmailField(max_length=256, unique=True, verbose_name="Email адрес пользователя")

    def __str__(self):
        return f'{self.id} {self.email}'
    
    def delete_soflty(self):
        """ Мягкое удаление.  
            Сама запись становится 'надгробием'
            с is_active = False """
        self.is_active = False
        self.save()
    
    @property
    def get_token(self):
        """
            Геттер сгенерированного токена  
        """
        return self._generate_jwt_token()
    

    def _generate_jwt_token(self):
        """
            Генерирация jwt токена.  
            ----------------------------------------------
            Внутри которого закодированна следующая информация:  
            -id аккаунта  
            -Время активации токена  
            -------------------------------------------------
            Каждый jwt токен актуален ровно сутки.  

            Время активации + 24 часа  
        """
        dt = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=1)

        token_payload = {
                'id': str(self.id),
                'exp': dt
                }
        token = str(jwt.encode(token_payload, settings.SECRET_KEY, algorithm='HS256'))
        
        return token
    