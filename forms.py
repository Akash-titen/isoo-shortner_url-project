from django import forms
from .models import URL

class URLForm(forms.ModelForm):
    custom = forms.CharField(required=False, max_length=32)
    class Meta:
        model = URL
        fields = ['long_url']
