from django.db.models import SET
from django.shortcuts import render

# Create your views here.
from django.template import loader
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth import logout, login
from .models import  RiderDetails

@login_required()
def home(request):
    templates = loader.get_template('home.html')
    return HttpResponse(templates.render({}, request))


@login_required()
def logout(request):
    logout(request)
    return redirect(login)



def about(request):
    templates = loader.get_template('about.html')
    return HttpResponse(templates.render())


@login_required()
def rider_details(request):
    rider_detail = RiderDetails.objects.all()
    context = {
        "rider_detail": rider_detail
    }
    print(rider_detail)
    templates = loader.get_template('rider_details.html')
    return HttpResponse(templates.render(context, request))



@login_required()
@csrf_exempt
def add_rider_details(request):
    r_name = request.POST['ride_name']
    r_gender = request.POST['ride_gender']
    r_id = request.POST['ride_id']
    r_location = request.POST['ride_location']
    r_t_c = request.POST['ride_tracking_number']


    record = RiderDetails(rider_name=r_name, rider_gender=r_gender, rider_id=r_id, rider_location=r_location, rider_tracking_code=r_t_c)
    record.save()
    templates = loader.get_template('rider_details.html')
    return  HttpResponse(templates.render())



@login_required()
def edit_rider_details(request,rider_details_id):
    update_rider_details = get_object_or_404(RiderDetails, pk=rider_details_id)
    if request.method == "POST":
        update_rider_details.rider_name = request.POST.get("ride_name")
        update_rider_details.rider_gender = request.POST.get("ride_gender")
        update_rider_details.rider_id = request.POST.get("ride_id")
        update_rider_details.rider_location = request.POST.get("ride_location")
        update_rider_details.rider_tracking_code = request.POST.get("ride_tracking_number")
        update_rider_details.save()
    return render(request, "update_rider_details.html", {"rider_details": update_rider_details})


@login_required()
def delete_rider_details(request,id):
    deleted_record = RiderDetails.objects.get(id=id)
    deleted_record.delete()
    context_dict = {"display_message": "Record deleted successfully"}
    template = loader.get_template('rider_details.html')
    return HttpResponse(template.render(context_dict, request))






















