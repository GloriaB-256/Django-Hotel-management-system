from django.shortcuts import render, redirect
from .models import Staff
from .forms import StaffForm, StaffLoginForm
from django.contrib.auth import login, logout

# Create your views here.
def loginpage(request):
    if request.method == 'POST':
        form = StaffLoginForm(request, data=request.POST )

        if form.is_valid():
            userDetails = form.get_user()
            loginpage(request, userDetails)
            return redirect('/')
        else:
            form = StaffLoginForm()

    return render(request, 'login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = StaffForm(request, data=request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')
        else:
            form = StaffForm
    return render(request, 'register.html')
