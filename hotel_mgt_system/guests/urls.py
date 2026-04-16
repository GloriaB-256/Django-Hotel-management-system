from django.urls import path
from guests.views import guestpage, guestListpage

urlpatterns = [
    path('/guest', guestpage, name='guest'),
    path('/guestList', guestListpage, name='guestList')
]