from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.template import loader
from django.views.decorators.csrf import csrf_exempt

from .forms import LogisticForm
from .models import Logistic


# Create your views here.



@login_required()
def logistic(request):
    logistics = Logistic.objects.all()
    if request.method == "POST":
        form = LogisticForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = LogisticForm()
    context = {
        "logistics": logistics,
        "form" : form
    }
    template = loader.get_template('logistic.html')
    return HttpResponse(template.render(context, request))



@login_required()
@csrf_exempt
def add_logistic(request):
    if request.method == "POST":
        form = LogisticForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = LogisticForm()
    context = {
        "form" : form
    }
    template = loader.get_template('logistic.html')
    return HttpResponse(template.render(context, request))



@login_required()
def edit_logistic(request,logistic_id):
    update_logistic = get_object_or_404(Logistic, pk=logistic_id)
    if request.method =="POST":
        update_logistic.customer_name = request.POST.get("customer_name")
        update_logistic.package = request.POST.get("package")
        update_logistic.price = request.POST.get("price")
        update_logistic.date_delivered = request.POST.get("date_delivered")
        update_logistic.save()
    return render(request,"update_logistic.html",{"logistic": update_logistic})



@login_required()
def delete_logistic(request,id):
    deleted_record = Logistic.objects.get(id=id)
    deleted_record.delete()
    context_dict = {"display_message": "Record deleted successfully"}
    template = loader.get_template('logistic.html')
    return HttpResponse(template.render(context_dict, request))
