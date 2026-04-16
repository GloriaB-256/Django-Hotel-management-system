from django import forms
from . models import Payment

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = '__all__'


        #  LABELS
        labels = {
            'guest_name': 'Guest Name',
            'paid': 'Amount paid',
            'pay': 'Paid by...',
            'Room_number': 'Room No.',
            
            
        }

        #  WIDGETS
        widgets = {
            'guest_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Fill in your name'
            }),
            'paid': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Amount paid'
            }),
            'pay': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Mode of payment'
            }),
            'Room_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Room No.'
            }),
        }

        #  ERROR MESSAGES
        error_messages = {
            'guest_name': {'required': "Please fill in your name!"},
            'paid': {'required': "Oops! you didn'tt include the amount paid"},
            'pay': {'required': "Please fill in the mode of payment"},
            'Roon_number': {'required': "Please fill in the room number"},

        }

        #------------- these are the validations i added............

    def clean_guest_name(self):
        guest_name = self.cleaned_data['guest_name']

        if len(guest_name) < 3:
            raise forms.ValidationError('The name should be more than 2 characters.')

        if any(char.isdigit() for char in guest_name):
            raise forms.ValidationError('Guest name should not contain numbers.')

        return guest_name
    
    def clean_contact(self):
        Paid = self.cleaned_data['Paid']

        if len(Paid) != 15:
            raise forms.ValidationError('Amount paid  must be exactly 15 characters.')

        if not Paid[1:].isdigit():
            raise forms.ValidationError('Amount must not contain letters.')

        return Paid