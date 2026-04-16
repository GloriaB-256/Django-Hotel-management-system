from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from staff.models import Staff

class StaffForm(UserCreationForm):

    class Meta:
        model = Staff
        fields = ['username', 'email', 'role', 'first_name', 'last_name', 'password1', 'password2']


class StaffLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'placeholder': 'Please enter username'
        }),
        error_messages = {
            'required': 'Please enter username'
            }

    )

    password = forms.CharField(error_messages={
        'required': 'Please enter your password'
    })