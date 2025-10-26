from django.conf import settings

import jwt



class JWTDecode:

    """ Этот класс предоставляет функционал кодирования и декодирования JWT-токенов
        ------------------------------------------
        главной причиной по которой этот функционал представлен в виде методов глассы -
        возможность сокрытия методов оперирующих с чувствительными данными, как например
        SECRET_KEY
        -----------------------------------------------------------
        Данный класс представлен как открытый интерфейс """
    
    # О кодировании и декодировании данных вы можете изучить больше
    # в models.Account.__generate_jwt_token() 
    
    
    def decode(self, token):
        return  self.__decode_jwt_token(self, token)
    


    def __decode_jwt_token(self, token):
        """ Декодирование JWT токена 
            Букввально обратный алгоритм к кодированию jwt
            """
        decoded_token = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        return decoded_token
