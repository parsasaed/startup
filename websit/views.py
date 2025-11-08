from django.shortcuts import render
from websit.form import ContactForm,StartupForm
from django.contrib import messages
from websit.models import Clients_Say,stuff

# Create your views here.
def home(request):
    return render(request, 'websit/index.html')

def about(request):
    stuffs=stuff.objects.filter(active=True)
    context={'stuffs':stuffs}
    return render(request, 'websit/about.html', context)

def contact(request):
    if request.method == 'POST':
        form=ContactForm(request.POST)
        if form.is_valid:
            form.save()
            messages.add_message(request, messages.SUCCESS, 'Your message has been sent')
        else:
             messages.add_message(request, messages.ERROR, 'Your message has not been sent')
    form=ContactForm()    
    
    return render(request, 'websit/contact.html',{'form':form})

def services(request):
    clints_say = Clients_Say.objects.all()
    context={'clints_say':clints_say}
    return render(request, 'websit/service.html', context)

def satartup(request):
    if request.method == 'POST':
        form=StartupForm(request.POST)
        if form.is_valid:
            form.save()
            messages.add_message(request, messages.SUCCESS, 'Your message has been sent')
        else:
             messages.add_message(request, messages.ERROR, 'Your message has not been sent')
    form=StartupForm()
    context={'form':form}
    return render(request, 'websit/index.html', context)