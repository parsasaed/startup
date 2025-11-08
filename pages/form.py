from django.forms import ModelForm
from pages.models import Qoute
from captcha.fields import CaptchaField

class QouteForm(ModelForm):
    captcha=CaptchaField()
    class Meta:
        model = Qoute
        fields = '__all__'