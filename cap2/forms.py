
from django import forms
from captcha.fields import CaptchaField


class myforms(forms.Form):
    name = forms.CharField(max_length=150)
    email = forms.EmailField(max_length=200)
    content = forms.CharField(widget=forms.Textarea,label='message')
    captcha = CaptchaField()
