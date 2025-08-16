from django import  forms
from django.contrib.auth.models import User
from .models import Destination
class RegiForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password','email']
        widgets={
            "username":forms.TextInput(attrs={'class':'form-control mb-2','placeholder':'Enter your name'}),
            "password":forms.PasswordInput(attrs={'class':'form-control mb-2','placeholder':'Enter a password'}),
            "email":forms.EmailInput(attrs={'class':'form-control mb-2','placeholder':'Enter email id'})
        }
class LogForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password']
        widgets={
            "username":forms.TextInput(attrs={'class':'form-control mb-2','placeholder':'Enter your name'}),
            "password":forms.PasswordInput(attrs={'class':'form-control mb-2','placeholder':'Enter the password'}),
        }
class DestinationForm(forms.ModelForm):
    class Meta:
        model=Destination
        fields=['Destination_Name','Description','Price','Image']
        widgets={
            "Destination_Name":forms.TextInput(attrs={'class':'form-control mb-2','placeholder':'Enter the Destination'}),
            "Description":forms.TextInput(attrs={'class':'form-control mb-2','placeholder':'Activities to do'}),
            "Price":forms.NumberInput(attrs={'class':'form-control mb-2','placeholder':'Total Expence'}),
            "Image":forms.FileInput(attrs={'class':'form-control mb-2'}),
        }
class EditDestinationForm(forms.ModelForm):
    class Meta:
        model=Destination
        fields=['Destination_Name','Description','Price','Image','Status']
        widgets={
            "Destination_Name":forms.TextInput(attrs={'class':'form-control mb-2','placeholder':'Enter the Destination'}),
            "Description":forms.TextInput(attrs={'class':'form-control mb-2','placeholder':'Activities to do'}),
            "Price":forms.NumberInput(attrs={'class':'form-control mb-2','placeholder':'Total Expence'}),
            "Image":forms.FileInput(attrs={'class':'form-control mb-2'}),
            'Status':forms.Select(attrs={'class':'form-control mb-2'})
        }
