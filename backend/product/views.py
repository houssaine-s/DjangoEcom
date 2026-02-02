from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, DetailProduct, Commande, LigneCommande
from user.models import User
from .forms import ProductForm, DetailProductFormSet
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.http import JsonResponse


def home(request):
    repairable = Product.objects.filter(reparation=True)[:24]
    product_slices = [repairable[i:i+4] for i in range(0, len(repairable), 4)]
    context = {
        'product_slices': product_slices
    }
    return render(request, "home.html", context)


def detail(request):
    return render(request, "detail.html",{})


def detail_products(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    detail_products = DetailProduct.objects.filter(id_product=product)
    top_products = Product.objects.order_by('-evaluation')[:5]
    context = {
        'product': product,
        'detail_products': detail_products,
        'prod': top_products,
        }
    return render(request, "product_details.html", context)

# def cart(request):
#     return render(request, "cart.html",{})

    
#cart methodes
#add product to cart
@login_required()
@require_POST
def add_product_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    commande, created = Commande.objects.get_or_create(id_client=request.user, etat='non_confirme')

    ligne_commande = LigneCommande.objects.filter(id_commande=commande, id_produit=product).first()

    if ligne_commande:
        ligne_commande.quantite += 1
        ligne_commande.save()
    else:
        LigneCommande.objects.create(id_commande=commande, id_produit=product, quantite=1)

    return JsonResponse({'status': 'success', 'message': 'Product added to cart'})

#display orders to the delivery guy
@login_required
def display_order(request):
    if not request.user.is_livreur:
        return redirect('index') 
    commandes = Commande.objects.filter(etat__in=['confirme', 'non_confirme', 'encours', 'livre']).select_related('id_client')

    commandes_by_state = {
        'non_confirme': [],
        'confirme': [],
        'encours': [],
        'livre': []
    }
    for commande in commandes:
        commandes_by_state[commande.etat].append(commande)

    context = {
        'commandes_by_state': commandes_by_state,
    }

    return render(request, 'commande.html', context)

#update order state
@login_required
def update_order_status(request, order_id, new_status):
    commande = get_object_or_404(Commande, id=order_id)
    
    if request.method == "POST":
        if request.user.is_livreur:
            commande.etat = new_status
            commande.save()
            return redirect('display_order')
        else:
            return redirect('index')
    
    return redirect('display_order')

#display cart
@login_required
def cart_detail(request):
    # commande = get_object_or_404(Commande, id_client=request.user, etat='non_confirme')
    commande, created = Commande.objects.get_or_create(id_client=request.user, etat='non_confirme')
    lignes_commande = LigneCommande.objects.filter(id_commande=commande)
    products = []
    total_commande = 0

    for ligne in lignes_commande:
        total_ligne_commande = ligne.quantite * ligne.id_produit.prix
        total_commande += total_ligne_commande
        products.append({
            'product': ligne.id_produit,
            'quantity': ligne.quantite,
            'total_ligne_commande': total_ligne_commande
        })

    context = {
        'products': products,
        'commande': commande,
        'total_commande': total_commande,
        'lignes_commande': lignes_commande
    }
    return render(request, 'cart.html', context)




# Increment quantity
@login_required
def increment_quantity(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    commande = get_object_or_404(Commande, id_client=request.user, etat='non_confirme')
    ligne_commande = get_object_or_404(LigneCommande, id_commande=commande, id_produit=product)

    ligne_commande.quantite += 1
    ligne_commande.save()
    
    return JsonResponse({'quantity': ligne_commande.quantite})

@login_required
def decrement_quantity(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    commande = get_object_or_404(Commande, id_client=request.user, etat='non_confirme')
    ligne_commande = get_object_or_404(LigneCommande, id_commande=commande, id_produit=product)

    if ligne_commande.quantite > 1:
        ligne_commande.quantite -= 1
        ligne_commande.save()
        response = {'quantity': ligne_commande.quantite}
    else:
        ligne_commande.delete()
        response = {'quantity': 0}

    return JsonResponse(response)

#delete product from cart
@login_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    commande = get_object_or_404(Commande, id_client=request.user, etat='non_confirme')
    ligne_commande = get_object_or_404(LigneCommande, id_commande=commande, id_produit=product)
    ligne_commande.delete()

    return redirect('cart')

#update the quantity by input
@login_required
@csrf_exempt
def update_quantity(request, product_id):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            new_quantity = data.get('quantity')

            if new_quantity is not None and new_quantity > 0:
                product = get_object_or_404(Product, id=product_id)
                commande = get_object_or_404(Commande, id_client=request.user, etat='non_confirme')
                ligne_commande = get_object_or_404(LigneCommande, id_commande=commande, id_produit=product)

                ligne_commande.quantite = new_quantity
                ligne_commande.save()

                return JsonResponse({'success': True})
            else:
                return JsonResponse({'success': False, 'error': 'Invalid quantity'}, status=400)
        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)

#confirm order
@login_required
def confirm(request):
    commande = get_object_or_404(Commande, id_client=request.user, etat='non_confirme')
    commande.etat = 'confirme'
    commande.save()
    return redirect('index')


#Product Views
# List view
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

#list products, top products and repaiable products
def index(request):
    products = Product.objects.all()
    top_products = Product.objects.order_by('-evaluation')[:10]
    repairable = Product.objects.filter(reparation=True)[:24]
    product_slices = [repairable[i:i+4] for i in range(0, len(repairable), 4)]
    

    if request.user.is_authenticated:
        commande, created = Commande.objects.get_or_create(id_client=request.user, etat='non_confirme')
        lignes_commande = LigneCommande.objects.filter(id_commande=commande)[:2]
        lignes = LigneCommande.objects.filter(id_commande=commande)
        total_commande = 0

        for ligne in lignes:
            total_ligne_commande = ligne.quantite * ligne.id_produit.prix
            total_commande += total_ligne_commande
        
        prods = [
            {
                'prod': ligne.id_produit,
                'qte': ligne.quantite
            }
            for ligne in lignes_commande
        ]
        return render(request, "index.html", {'total_commande': total_commande, 'prods': prods, 'products': products, 'top_products': top_products, 'product_slices': product_slices})
    return render(request, "index.html", {'products': products, 'top_products': top_products, 'product_slices': product_slices})



def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    detail_images = DetailProduct.objects.filter(id_product=product)
    return render(request, 'product_detail.html', {'product': product, 'detail_images': detail_images})


def product_create(request):
    if request.method == 'POST':
        product_form = ProductForm(request.POST, request.FILES)
        detail_formset = DetailProductFormSet(request.POST, request.FILES, instance=Product())
        if product_form.is_valid() and detail_formset.is_valid():
            product = product_form.save()
            detail_formset.instance = product
            detail_formset.save()
            return redirect('product_list')
    else:
        product_form = ProductForm()
        detail_formset = DetailProductFormSet()
    
    return render(request, 'product_form.html', {
        'product_form': product_form,
        'detail_formset': detail_formset,
    })


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product_form = ProductForm(request.POST, request.FILES, instance=product)
        detail_formset = DetailProductFormSet(request.POST, request.FILES, instance=product)
        if product_form.is_valid() and detail_formset.is_valid():
            product_form.save()
            detail_formset.save()
            return redirect('product_detail', pk=pk)
    else:
        product_form = ProductForm(instance=product)
        detail_formset = DetailProductFormSet(instance=product)
    
    return render(request, 'product_form.html', {
        'product_form': product_form,
        'detail_formset': detail_formset,
    })


# Delete view
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'product_confirm_delete.html', {'product': product})
