from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, UserManager # type: ignore
from django.db import models # type: ignore
from django.utils import timezone # type: ignore

# Create your models here.

class CustomUserManager(UserManager):
    def _create_user(self, firstname, lastname, email, password, **extra_fields):
        if not email:
            raise ValueError('The given email is not valid')
        
        email = self.normalize_email(email)
        user = self.model(firstname=firstname, lastname=lastname, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)    
        return user
    
    def create_user(self, firstname=None, lastname=None, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(firstname, lastname, email, password, **extra_fields)
    
    def create_superuser(self, firstname=None, lastname=None, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self._create_user(firstname, lastname, email, password, **extra_fields)
                                 
class User(AbstractBaseUser, PermissionsMixin):
    
    email = models.EmailField(blank=True, default='', unique=True)
    firstname = models.CharField(max_length=55, blank=True, default='')
    lastname = models.CharField(max_length=55, blank=True, default='')
    username = models.CharField(max_length=55, blank=True, default='')

    ####################################################
    is_livreur = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    ####################################################

    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    date_joined = models.DateTimeField(default=timezone.now)
    last_login = models.DateTimeField(blank=True, null=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    EMAIL_FIELD = 'email'
    REQUIRED_FIELDS = ['firstname', 'lastname']

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def get_full_name(self):
        return self.firstname + ' ' + self.lastname
    
    def get_short_name(self):
        return self.firstname or self.lastname or self.email.split('@')[0]
    

class Admin(User):
    telephone = models.CharField(max_length=15, blank=True, default='')
    adresse = models.CharField(max_length=255, blank=True, default='')

    class Meta:
        verbose_name = 'Admin'
        verbose_name_plural = 'Admins'

class Livreur(User):
    telephone = models.CharField(max_length=15, blank=True, default='')
    adresse = models.CharField(max_length=255, blank=True, default='')

    class Meta:
        verbose_name = 'Livreur'
        verbose_name_plural = 'Livreurs'
