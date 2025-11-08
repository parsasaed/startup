from django.forms import ModelForm
from websit.models import Contact,Startup
from captcha.fields import CaptchaField

class ContactForm(ModelForm):
    captcha=CaptchaField()
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']

class StartupForm(ModelForm):
    class Meta:
        model = Startup
        fields = ['email']