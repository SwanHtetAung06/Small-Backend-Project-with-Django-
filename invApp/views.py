from django.shortcuts import render, redirect
from .forms import ProductForm
from .models import Product
# Create your views here.


# create view
def create_view(req):
    form = ProductForm()
    if req.method == "POST":
        form = ProductForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('list')
    return render(req, 'invApp/product_form.html', {'form': form})
# read view


def read_view(req):
    products = Product.objects.all()
    return render(req, 'invApp/list.html', {'products': products})

# update view


def update_view(req, product_id):
    product = Product.objects.get(product_id=product_id)
    form = ProductForm(instance=product)
    if req.method == "POST":
        form = ProductForm(req.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('list')
    return render(req, 'invApp/product_form.html', {'form': form})
# delete view


def delete_view(req, product_id):
    product = Product.objects.get(product_id=product_id)
    if req.method == "POST":
        product.delete()
        return redirect('list')
    return render(req, 'invApp/confirm.html', {'product': product})
    # home view


def home_view(req):
    return render(req, 'invApp/home.html')
