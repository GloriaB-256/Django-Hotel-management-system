from django import forms
from rooms.models import Room, RoomType


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = "__all__"

        #  LABELS
        labels = {
            'room_number': 'Room Number',
            'room_type': 'Room Type',
            
        }

        #  WIDGETS
        widgets = {
            'room_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter room number'
            }),
            'room_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'status': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. available / occupied'
            }),
        }

        #  ERROR MESSAGES
        error_messages = {
            'room_number': {'required': "Hey, you forgot the room number!"},
            'room_type': {'required': "Oops! you didn't add the room type"}
        }


class RoomTypeForm(forms.ModelForm):
    class Meta:
        model = RoomType
        fields = ['name', 'price']

        #  LABELS
        labels = {
            'name': 'Room Type Name',
            'price': 'Price (UGX)',
        }

        #  WIDGETS
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Deluxe, Standard'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price'
            }),
        }

        #  ERROR MESSAGES
        error_messages = {
            'name': {'required': 'Please enter the name of the room type'},
            'price': {'required': 'Seems like you have forgotten to add the price!'}
        }