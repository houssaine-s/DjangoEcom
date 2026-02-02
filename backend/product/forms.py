from django import forms
from .models import Product, DetailProduct



class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['type', 'nom', 'description', 'prix', 'reparation', 'quantite_stock', 'evaluation', 'path']
        widgets = {
            'type': forms.Select(choices=Product._meta.get_field('type').choices),
        }

class DetailProductForm(forms.ModelForm):
    class Meta:
        model = DetailProduct
        fields = ['path']

# DetailProductFormSet = forms.inlineformset_factory(Product, DetailProduct, form=DetailProductForm, extra=3, can_delete=True)

DetailProductFormSet = forms.inlineformset_factory(
    Product, 
    DetailProduct, 
    form=DetailProductForm, 
    extra=5,  # Display only one additional image form initially
    can_delete=True
)

