from django.shortcuts import render, redirect
from .models import Category, Product


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def menu_page(request):
    categories = Category.objects.all()
    products = Product.objects.all()

    product_id = request.GET.get('add')
    if product_id:
        cart = request.session.get('cart', {})
        cart[product_id] = cart.get(product_id, 0) + 1
        request.session['cart'] = cart
        return redirect('menu')

    return render(request, 'menu.html', {'categories': categories, 'products': products})


def cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        items.append({'product': product, 'quantity': quantity})
        total += product.price * quantity
    return render(request, 'cart.html', {'items': items, 'total': total})


def checkout(request):
    if request.method == 'POST':

        request.session['cart'] = {}
        return redirect('thanks')
    return render(request, 'checkout.html')


def thanks(request):
    return render(request, 'thanks.html')