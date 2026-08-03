from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.template import loader
from django.views.decorators.csrf import csrf_exempt

from .forms import ProDetailsForm
from .models import ProDetails


# Create your views here.


@login_required
def pro_details(request):
    pro_details = ProDetails.objects.all()

    if request.method == "POST":
        form = ProDetailsForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ProDetailsForm()
    context = {
        "pro_details": pro_details,
        "form" : form
    }
    templates = loader.get_template('pro_details.html')
    return HttpResponse(templates.render(context, request))



@login_required
@csrf_exempt
def add_pro_details(request):
    if request.method == "POST":
        form = ProDetailsForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ProDetailsForm()

    context = {
        "form": form
    }
    templates = loader.get_template('pro_details.html')
    return  HttpResponse(templates.render(context, request))



@login_required
def edit_pro_details(request,pro_details_id):
    update_pro_details = get_object_or_404(ProDetails, pk=pro_details_id)
    if request.method == "POST":
        update_pro_details.pro_name = request.POST.get("pro_name")
        update_pro_details.phone_number = request.POST.get("number")
        update_pro_details.location = request.POST.get("location")
        update_pro_details.pro_fee = request.POST.get("fee")
        update_pro_details.availability = request.POST.get("available")
        update_pro_details.save()
    return render(request,"update_pro_details.html", {"pro_details": update_pro_details})


@login_required
def delete_pro_details(request,id):
    deleted_record = ProDetails.objects.get(id=id)
    deleted_record.delete()
    context_dict = {"display_message": "Record deleted successfully"}
    template = loader.get_template('pro_details.html')
    return HttpResponse(template.render(context_dict, request))

