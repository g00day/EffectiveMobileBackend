from rest_framework import status

from rest_framework.views import APIView
from rest_framework.response import Response

from .serailizers import *

from .validators import is_account_exist_by_id

from .decorators import are_same_users



class Register(APIView):
    
    def post(self, request):
        data = request.data.get("user_data")
        
        serializer = RegistrationSerializer(data=data) # Передаем данные в сериализатор

        # Производим валидацию и извлекаем уже валидированные данные
        serializer.is_valid(raise_exception=True) 
        validated_data = serializer.validated_data 

        id = serializer.save()

        return Response({"msg": f"user with {validated_data["email"]} email created with {id} id"}, status=status.HTTP_201_CREATED)


class Authentication(APIView):

    serializer_class = AuthenticationSerializer
    
    def post(self, request):
        data = request.data.get("auth_data", {})

        serializer = self.serializer_class(data=data)
        serializer.is_valid(raise_exception=True)

        return Response(serializer.data, status=status.HTTP_200_OK)
    


class AccountData(APIView):
    """ Представление которое обрабатывает Получение&Изменение&Удаление аккаунта
        -------------------------------------------------------------------------
        Поскольку предполагается что аккаунт может быть прочтён другим пользователем
        Или вовсе неавторизированным пользователем
        
        Методы обрабатывающие PUT и DELETE HTTP-методы покрыты декоратором are_same_users
        Который проверяет является ли объект аккаунта полученный в get_object() тем же,
        что и аккаунт авторизованный в запросе
      """
      
    serializer_class = AccountDataSerializer

    def get_object(self, id):
        """ Получение необходимого объекта пользователя из базы данных
            по предоставленному id
            
            И проверка существует ли этот аккаунт вообще
            при помощи помощью validators.is_account_exists_by_id"""
        
        is_account_exist_by_id(id) # проверка существует ли такой аккаунт вообще
        account = Account.objects.get(id=id)
        return account
    
    def get(self, request, id): 
        account = self.get_object(id)

        serializer = self.serializer_class(instance=account)
        return Response(serializer.data, status.HTTP_200_OK)
    
    @are_same_users
    def put(self, request, id):
        account = self.get_object(id)

        serializer = self.serializer_class(instance=account, data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status.HTTP_202_ACCEPTED)
    
    @are_same_users
    def delete(self, request, id):
        account = self.get_object(id)

        account.delete_soflty()

        return Response({"msg": "Account was deleted"}, status.HTTP_200_OK)