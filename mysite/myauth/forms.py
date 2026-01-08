from django import forms
from django.contrib.auth.models import Group
from django.core import validators

from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = 'user', 'agreement_accepted', 'avatar'