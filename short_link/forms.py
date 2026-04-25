from django import forms
from .models import ShortLink

class LinkForm(forms.ModelForm):
    class Meta:
        model = ShortLink
        fields = ['original_link', 'slug']

    slug = forms.CharField(required=False, max_length=8, label='Custom Slug')
