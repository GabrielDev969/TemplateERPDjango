from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

UserModel = get_user_model()


class EmailBackend(ModelBackend):
    """
    Authentication backend using email as the login identifier.
    Since CustomUser.USERNAME_FIELD = 'email', the parent ModelBackend
    already resolves 'username' → email lookup. This subclass is explicit
    and removes the implicit default ModelBackend fallback.
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        return super().authenticate(request, username=username, password=password, **kwargs)
