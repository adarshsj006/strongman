from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


#
# login.
class Login(AbstractUser):
    is_Client = models.BooleanField(default=False)
    is_Trainer = models.BooleanField(default=False)

#
# #client form
class Client(models.Model):
    user = models.OneToOneField(Login, on_delete=models.CASCADE, related_name='client')
    client_name =models.CharField(max_length=50)
    client_email = models.EmailField()
    client_phonenumber = models.CharField(max_length=10)
    datetime = models.DateTimeField(auto_now_add=True)
    profile_image = models.ImageField(upload_to='client/')


# trainerform
class Trainer(models.Model):
    user=models.OneToOneField(Login,on_delete=models.CASCADE,related_name='trainer')
    trainer_name = models.CharField(max_length=50)
    trainer_email = models.EmailField()
    datetime = models.DateTimeField(auto_now_add=True)
    trainer_phonenumber = models.CharField(max_length=10)
    profile_image = models.ImageField(upload_to='manager/')