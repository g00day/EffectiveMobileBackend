from rest_framework import serializers

from .models import Account

from .validators import check_user_authentication

from django.contrib.auth import authenticate



class RegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = Account
        fields = ('email', 'password', 'name', 'surname', 'id')

    def create(self, validated_data):
        email = validated_data["email"].lower()
        name = validated_data["name"]
        surname = validated_data["surname"]
        password = validated_data["password"]

        # Тут происходит  создание аккаунта(подробнее изучить модель можно в models.py)
        # И установка пароля с помощью set_password, встроенного метода
        # В переопределяемой абстрактной модели пользователя
        user = Account.objects.create(username=email, email=email, name=name, surname=surname)
        user.set_password(password)
        user.save()

        return user.id
    
    
class AuthenticationSerializer(serializers.Serializer):

    id = serializers.UUIDField(read_only=True)
    email = serializers.EmailField(max_length=256, write_only=True)
    password = serializers.CharField(max_length=128, write_only=True)
    token = serializers.CharField(max_length=255, read_only=True)

    def validate(self, data):
        """
            Метод валидирует все данные переданные в сериализатор 
            и если они валидны - возвращает jwt токен.
        """

        email = data["email"].lower()
        password = data["password"]

        user = authenticate(username=email, email=email, password=password)
        check_user_authentication(user)

        return {
            'id': user.id,
            'token': user.get_token,
        } 
    

class AccountDataSerializer(serializers.ModelSerializer):
    id = serializers.EmailField(required=False, read_only=True) # Это поле доступно только для чтения
    

    class Meta:

        model = Account
        fields = ("id", "email", "name", "surname")