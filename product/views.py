from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.template import loader
from django.views.decorators.csrf import csrf_exempt

from .forms import ProductForm
from .models import Product

# Create your views here.

@login_required()
def product(request):
    products = Product.objects.all()
    if request.method == "POST":
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ProductForm()
    context_dict =  {
        "products": products,
        "form" : form
    }
    templates = loader.get_template('product.html')
    return HttpResponse(templates.render(context_dict, request))



@login_required()
@csrf_exempt
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ProductForm()
    context = {
        "form" : form
    }
    template = loader.get_template('product.html')
    return HttpResponse(template.render(context, request))



@login_required()
def edit_product(request,product_id):
    update_product = get_object_or_404(Product, pk=product_id)
    if request.method == "POST":
        update_product.company_name = request.POST.get("c_name")
        update_product.company_location = request.POST.get("location")
        update_product.product_type = request.POST.get("p_type")
        update_product.company_email = request.POST.get("c_email")
        update_product.save()
    return render(request, "update_product.html", {"product": update_product})


@login_required()
def delete_product(request,id):
    deleted_record = Product.objects.get(id=id)
    deleted_record.delete()
    context_dict = {"display_message": "Record deleted successfully"}
    template = loader.get_template('product.html')
    return HttpResponse(template.render(context_dict, request))