from django import forms
from django.contrib.auth.models import Group
from django.core import validators

from .models import Product, Order


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = 'name', 'price', 'description', 'discount', 'created_by'


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['delivery_address', 'promocode', 'products']
        widgets = {
            'delivery_address': forms.Textarea(attrs={'rows': 3}),
            'promocode': forms.TextInput(attrs={'placeholder': 'Enter promocode if you have one'}),
            'products': forms.CheckboxSelectMultiple(),
        }




class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ["name"]