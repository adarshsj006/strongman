from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Client, Trainer, Login


class Loginregister(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label="password",widget=forms.PasswordInput)
    password2 = forms.CharField(label="conform password", widget=forms.PasswordInput)

    class Meta:
        model = Login
        fields = ('username','password1','password2',)

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = '__all__'
        exclude = ('user',)


class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = '__all__'
        exclude = ('user',)
