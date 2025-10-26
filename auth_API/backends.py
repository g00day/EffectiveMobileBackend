from .models import Account
from rest_framework.authentication import BaseAuthentication

from rest_framework.exceptions import AuthenticationFailed
import jwt

from .utils import JWTDecode



class JWTAuthentication(BaseAuthentication):
    """ Расширяет BaseAuthentication
    Этот бэкенд используется в REST_FRAMEWORK['DEFAULT_AUTHENTICATICATION_CLASSES']

    Он предоставляет функционал аутентификации пользователя по его токену.

    В качестве бэкенда аутентификации он принимает заголовки запроса и ищет
    заголовок авторизации, в котором указан токен.
    """

    def authenticate(self, request):
        token = request.headers.get('Authorization')

        if not token:
            return None

        try:
            payload = JWTDecode.decode(JWTDecode, token)
            user = Account.objects.get(id=payload['id'])
            return (user, None)
                
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed('JWT token has expired')
        except jwt.InvalidTokenError:
            raise AuthenticationFailed('Invalid JWT token')
        except Account.DoesNotExist:
            raise AuthenticationFailed('No user found for given token')