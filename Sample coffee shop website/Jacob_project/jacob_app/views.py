from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from .models import Coffee, Customer
import os
from datetime import datetime
from .forms import CoffeeForm,CustomerForm,OtherForm
import logging
import re
#from .forms import FormInput
# Create your views here.
logger = logging.getLogger(__name__)
def index(request):
    
    return HttpResponse("Hello, world. You are at jacobs app.")

def new_template(request):
    name=datetime.today().strftime('%Y-%m-%d')
    os.system('calc')
    return render(request, 'template1.html', {"name":name} )
#def data_display(request):
   #this no work
 ##      f_name = request.POST.get(id ='first_name')
   #     if (True):#check if the form input is valid
   #         render(request, "Jacob_Data")
   # else:
    #    return render(request, "Jacob_Form.html")
    
def form_render(request):
    form1 = CoffeeForm(request.POST or None)
    form2 = CustomerForm(request.POST or None, request.FILES or None)
    form3 = OtherForm(request.POST or None)
    pworderror = ["","","","",""]
    if request.method == "POST":

        if form1.is_valid() and form2.is_valid():
            password = form2.cleaned_data['s_password']
            postal_code = form2.cleaned_data['s_postal_code']
            is_valid_p_code = re.search(r'[A-za-z][0-9][A-za-z][0-9][A-za-z][0-9]', postal_code)
            is_ten = (len(password)>10)
            has_letter = re.search(r'[A-Za-z]', password)
            has_number = re.search(r'\d', password)
            has_special = re.search(r'[^A-Za-z0-9]', password)
            
            if(not(has_letter)):
               pworderror[0] = "<p style = \"color:tomato\">The password must have at least one letter. </p>"
            else:
                 pworderror[0] = "<p style = \"color:green\">The password has one letter. </p>"
            if(not(has_number)):
                pworderror[1] = "<p style = \"color:tomato\">The password must have at least one number. </p>" 
            else:
                pworderror[1] = "<p style = \"color:green\">The password has one number. </p>"
            if(not(has_special)):
                pworderror[2] = "<p style = \"color:tomato\">The password must have at least one special Character.</p> "
            else:
                pworderror[0] = "<p style = \"color:green\">The password has one special Character</p>"
            if(not(is_ten)):
                pworderror[3] = "<p style = \"color:tomato\">The password must be at least 10 characters long.</p> " 
            else:
                pworderror[3] = "<p style = \"color:green\">The password is 10 characters long</p>"
            if(not(is_valid_p_code)):
                pworderror[4] = "<p style = \"color:tomato\">The Postal code does not fit the A1B2C4 format.</p> "
            else:
                pworderror[4] = "<p style = \"color:green\">Postal Code is in a valid format</p>"
            if(is_ten and has_letter and has_number and has_special):
                coffee= form1.save()
                customer = form2.save(commit = False)
                customer.s_order = coffee
                customer.save()
                logger.debug("Successful Form Entry!")
                #redirect
                return HttpResponseRedirect("/Jacob_Data/")
    return render(request, "Jacob_Form.html", {"form1":form1, "form2":form2, "form3":form3, "pworderror":pworderror} )

        
  
  
def data(request):

  data_customer = Customer.objects.all()
  data_coffee = Coffee.objects.all()
  arbitrary_list = ["jacob", "patton", "991726430"]
  return render(request,"Jacob_Data.html", {'data_coffee':data_coffee, 'data_customer':data_customer, "arbitrary_list":arbitrary_list})
