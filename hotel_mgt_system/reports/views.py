from django.shortcuts import render
from payments.models import Payment
from django.db.models import Sum
from django.utils.dateparse import parse_date


def reports_dashboard(request):
    payments = Payment.objects.all()

    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    #  Apply filter only if both dates exist
    if start_date and end_date:
        payments = payments.filter(
            payment_date__date__range=[start_date, end_date]
        )

    total_revenue = payments.aggregate(Sum('Paid'))['Paid__sum'] or 0

    context = {
        'payments': payments,
        'total_revenue': total_revenue,
        'start_date': start_date,
        'end_date': end_date,
    }

    return render(request, 'reports.html', context)