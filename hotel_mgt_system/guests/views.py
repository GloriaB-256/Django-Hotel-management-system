from django.shortcuts import render, redirect
from .models import Guest
from .forms import GuestForm

# Create your views here.
def guestpage(request):
    if request.method == 'POST':
        form = GuestForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/guests/guest')
    else:
        form = GuestForm()

    return render(request, 'guest.html', {'form': form})


def guestListpage(request):
    all_guests = Guest.objects.all()
    context = {
        'guests': all_guests
    }
    return render(request, 'guestList.html', context)