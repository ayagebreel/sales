from django import forms
from .models import Employee, Client, Product, Sale

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'email']


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'phone']


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price']


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['employee','client','product','quantity']