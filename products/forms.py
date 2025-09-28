from django import forms
from .models import Product
from .models import post
class ProductForm(forms.ModelForm):
    
    class Meta:
        model = Product
        fields = '__all__'



class postForm(forms.ModelForm):
    
    class Meta:
        model = post
        fields = ["product", "subject", "content"]

    