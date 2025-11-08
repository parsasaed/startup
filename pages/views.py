from django.shortcuts import render
from pages.models import Qoute
from pages.form import QouteForm
from django.contrib import messages

# Create your views here.
def feature(request):
    return render(request, 'pages/feature.html')

def price(request):
    if request.method == 'POST':
        form=QouteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request, messages.SUCCESS, 'Your message has been sent')
        else:
            messages.add_message(request, messages.ERROR, 'Your message has not been sent')
    form=QouteForm()
    context={'form':form}
    return render(request, 'pages/price.html', context)

def qoute(request):
    return render(request, 'pages/quote.html')

