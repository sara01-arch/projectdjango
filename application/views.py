
from urllib import request

from django.shortcuts import render
from .models import *
from django.contrib import messages

# Create your views here.
def home(request):
    products= Product.objects.all()
    allCategory = Category.objects.all()
    context = {"products":products, "allCategory": allCategory}
    return render(request, 'home.html', context)


def about(request):
    allCategory = Category.objects.all()
    context = {"allCategory": allCategory}
    return render(request, 'about.html', context)

def contact(request):
    allCategory = Category.objects.all()
    context = {"allCategory": allCategory}
    if request.method == "POST":
        contact_firstname = request.POST.get('firstname')
        contact_lastname = request.POST.get('lastname')
        contact_email = request.POST.get('email')
        contact_comment = request.POST.get('comment')
        contact_terms = request.POST.get('terms')
        #validimi
        if not contact_firstname or not contact_lastname or not contact_email or not contact_comment:
            messages.error(request, "please fill all the fields")
            return render(request, 'contact.html', context)
        Contact(
    contact_name=contact_firstname,
    contact_surname=contact_lastname,
    contact_email=contact_email,
    contact_comment=contact_comment,
    contact_terms=contact_terms
    ).save()
    messages.success(request, "your message has been sent successfully")
    # return render(request, "contact.html")
    return render(request, "contact.html", context)

def detailProduct(request, slug):
    allCategory = Category.objects.all()
    productDetail = Product.objects.get(product_slug=slug)
    context = {"productDetail": productDetail, "allCategory": allCategory}
    return render(request, 'detailProduct.html', context)

def product(request):
    allCategory = Category.objects.all()
    products = Product.objects.all()
    context = {"products": products, "allCategory": allCategory}
    return render(request, 'product.html', context)


def category(request, slug):
    detailCategory = Category.objects.get(category_slug=slug)
    allCategory = Category.objects.all()
    allProductsCategory = Product.objects.filter(product_category=detailCategory)
    context = {"detailCategory": detailCategory, "allCategory": allCategory, "allProductsCategory": allProductsCategory}
    return render(request, 'category.html', context)