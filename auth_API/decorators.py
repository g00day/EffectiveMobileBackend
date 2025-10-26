from django.core.exceptions import PermissionDenied


def are_same_users(func):
    """ Этот декоратор используется только в методе работы с аккаунтом
        ----------------------------------------------------
        Он проверяет является ли пользователь полученный методе представления get_object 
        тем пользователем что авторизирован в запросе"""

    def _wrapper(*args, **kwargs):
        id = kwargs["id"]

        if args[1].user != args[0].get_object(id):
            raise PermissionDenied()
        
        return func(*args, **kwargs)
        
    return _wrapper
