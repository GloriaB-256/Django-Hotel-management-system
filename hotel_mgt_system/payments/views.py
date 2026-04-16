from django.shortcuts import render,redirect
from .models import Payment
from .forms import PaymentForm

# Create your views here.
def  paymentpage(request):
    if request.method == 'POST':
         form = PaymentForm(request.POST)
         if form.is_valid():
             form.save()
             return redirect('/guests/guest')
    else:
        form = PaymentForm()

    return render(request, 'payment.html', {'form': form})

     
   
def paymentList(request):
    all_payments = Payment.objects.all()
    context = {
        'payments': all_payments
    }
    return render(request, 'paymentList.html', context)
