from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.template import loader
from django.views.decorators.csrf import csrf_exempt

from .models import Service
from .forms import ServiceForm


# Create your views here.
@login_required()
def service(request):
    services = Service.objects.all()
    if request.method == "POST":
        form = ServiceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ServiceForm()
    context = {
        "services": services,
        "form" : form
    }
    templates = loader.get_template('service.html')
    return HttpResponse(templates.render(context, request))


@login_required()
@csrf_exempt
def add_service(request):
    if request.method == "POST":
        form = ServiceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ServiceForm()
    context = {
        "form": form
    }
    templates = loader.get_template('service.html')
    return  HttpResponse(templates.render(context, request))

@login_required()
def edit_service(request,service_id):
    update_service = get_object_or_404(Service, pk=service_id)
    if request.method == "POST":
        update_service.service_name = request.POST.get("s_name")
        update_service.service_type = request.POST.get("s_type")
        update_service.service_class = request.POST.get("s_class")
        update_service.service_model = request.POST.get("s_model")
        update_service.save()  # Updates existing record
    return render(request, "update_service.html", {"service": update_service})

@login_required()
def delete_service(request,id):
    deleted_record = Service.objects.get(id=id)
    deleted_record.delete()
    context_dict = {"display_message": "Record deleted successfully"}
    template = loader.get_template('service.html')
    return HttpResponse(template.render(context_dict, request))