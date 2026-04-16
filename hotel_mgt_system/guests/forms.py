from django import forms
from guests.models import Guest


class GuestForm(forms.ModelForm):
    class Meta:
        model = Guest
        fields = "__all__"

        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'contact': 'Phone Number',
            'email': 'Email Address',
            'room_type': 'Room Type',
            'registered_date': 'Registration Date',
        }


        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter first name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter last name'
            }),
            'contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+256XXXXXXXXX'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email'
            }),
            'room_type': forms.Select(attrs={
                'class': 'form-control'
            }),

            
            'registered_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
        }
        error_messages = {
            'first_name':{'required': 'Hey, you forgot to add your first name.'},
            'last_name':{'required': 'Hey, you forgot to add your last name.'},
            'contact':{'required': 'Oops you missed to add your contact.'},
            'email':{'required': 'Please add your email address as well.'},
            'room_type':{'required': 'You may need to add the room type. '},
            'registered_date':{'required': 'Hey, you forgot to add the date as well !'}

        }

           #------------- these are the validations i added............

    def clean_first_name(self):
        first_name = self.cleaned_data['first_name']

        if len(first_name) < 3:
            raise forms.ValidationError('Hey, the name should be more than 2 characters.')

        if any(char.isdigit() for char in first_name):
            raise forms.ValidationError('First name should not contain numbers.')

        return first_name


    def clean_last_name(self):
        last_name = self.cleaned_data['last_name']

        if len(last_name) < 3:
             raise forms.ValidationError('Hey, the name should be more than 2 characters.')

        if any(char.isdigit() for char in last_name):
            raise forms.ValidationError('Last name should not contain numbers.')

        return last_name


    def clean_contact(self):
        contact = self.cleaned_data['contact']

        if not contact.startswith('+256'):
             raise forms.ValidationError('Phone number must start with +256.')

        if len(contact) != 13:
            raise forms.ValidationError('Phone number must be exactly 13 characters.')

        if not contact[1:].isdigit():
            raise forms.ValidationError('Phone number must not contain letters.')

        return contact