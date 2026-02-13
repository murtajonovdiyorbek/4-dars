from django.shortcuts import render
from .models import Category, Product

def home(request):
    categories = Category.objects.all()
    products = Product.objects.select_related('category').all()
    return render(request, 'app/index.html',
{
        'categories': categories,
        'products': products
    })

def about(request):
    return render(request, 'app/about.html')


def contact(request):
    return render(request, 'app/contact.html')


def category(request):
    categories = Category.objects.all()
    return render(request, 'app/categories.html', {'categories': categories})


def product(request):
    products = Product.objects.select_related('category').all()
    return render(request, 'app/products.html', {'products': products})


def available(request):
    products = Product.objects.select_related('category').filter(is_available=True)
    return render(request, 'app/available.html', {'products': products})