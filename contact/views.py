from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.template import loader
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

from .forms import ContactForm
from .models import Contact

# Create your views here.

@login_required
def contact(request):
    contacts = Contact.objects.all()
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ContactForm()
    context = {
        "contacts": contacts,
        "form": form
    }
    templates = loader.get_template('contact.html')
    return HttpResponse(templates.render(context, request))



@login_required()
@csrf_exempt
def add_contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = ContactForm()
    context = {
        "form": form
    }
    template = loader.get_template('contact.html')
    return HttpResponse(template.render(context, request))



@login_required()
def edit_contact(request,contact_id):
    update_contact = get_object_or_404(Contact, pk=contact_id)
    if request.method == "POST":
        update_contact.first_name = request.POST.get("f_name")
        update_contact.last_name = request.POST.get("l_name")
        update_contact.phone_number = request.POST.get("phone_number")
        update_contact.save()  # Updates existing record
    return render(request, "update_contact.html", {"contact": update_contact})



@login_required()
def delete_contact(request,id):
    deleted_record = Contact.objects.get(id=id)
    deleted_record.delete()
    context_dict = {"display_message": "Record deleted successfully"}
    template = loader.get_template('contact.html')
    return HttpResponse(template.render(context_dict, request))