from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.template import loader
from django.views.decorators.csrf import csrf_exempt

from .forms import Customer_detailsForm
from customer_details.models import Customer_details
# Create your views here.



@login_required()
def customer_details(request):
    customer_detail = Customer_details.objects.all()
    if request.method == "POST":
        form = Customer_detailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = Customer_detailsForm()
    context = {
        'customer_detail': customer_detail,
        "form": form
    }
    template = loader.get_template('customer_details.html')
    return HttpResponse(template.render(context, request))



@login_required()
@csrf_exempt
def add_customer_details(request):

    if request.method == "POST":
        form = Customer_detailsForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = Customer_detailsForm()
    context = {
        "form": form
    }
    template = loader.get_template('customer_details.html')
    return HttpResponse(template.render(context, request))


@login_required()
def delete_customer_details(request,id):
    deleted_record = Customer_details.objects.get(id=id)
    deleted_record.delete()
    context_dict = {"display_message": "Record deleted successfully"}
    template = loader.get_template('customer_details.html')
    return HttpResponse(template.render(context_dict,request))



@login_required()
def edit_customer_details(request, customer_details_id):
    update_customer_details = get_object_or_404(Customer_details, pk=customer_details_id)
    if request.method == "POST":
        update_customer_details.customer_name = request.POST.get("cus_name")
        update_customer_details.phone_number = request.POST.get("p_number")
        update_customer_details.payment_type = request.POST.get("p_type")
        update_customer_details.amount = request.POST.get("amount")
        update_customer_details.date = request.POST.get("date")
        update_customer_details.save()
    return render(request,"update_customer_details.html", {"customer_details": update_customer_details})


