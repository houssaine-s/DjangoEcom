from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend

UserModel = get_user_model()

class CustomAuthBackend(ModelBackend):
    def authenticate(self, request, email=None, password=None, **kwargs):
        try:
            users = UserModel.objects.filter(email=email)
            for user in users:
                if user.check_password(password):
                    return user
            
            return user
        except UserModel.DoesNotExist:
            return None
