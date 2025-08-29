from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm
from .cart import Cart

def List_Products(request):
    products = Product.objects.all()
    return render(request, "catalogue/product_list.html", {"products": products})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, "catalogue/product_detail.html", {"product": product})

def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "catalogue/product_form.html", {'form': form})

def add_to_cart(request, id):
    cart = Cart(request)
    cart.add(product_id=id)
    return redirect('cart_detail')

def cart_detail(request):
    cart = Cart(request)
    products = []
    total = 0
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(pk=product_id)
        except Product.DoesNotExist:
            continue  
        products.append({
            'product': product,
            'quantity': quantity,
            'subtotal': product.price * quantity
        })
        total += product.price * quantity
    return render(request, 'catalogue/cart_detail.html', {'products': products, 'total': total})

def remove_from_cart(request, id):
    cart = Cart(request)
    cart.remove(product_id=id)
    return redirect('cart_detail')