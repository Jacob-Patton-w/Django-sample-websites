from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.views.decorators.csrf import requires_csrf_token

import datetime
# Create your views here.
from .forms import SignUpForm, RegForm
@requires_csrf_token
def signupPage(request):
    if request.method == "GET":
        s_forms = SignUpForm()
        template = loader.get_template('SignupPage.html')
        n_forms = RegForm()
        return HttpResponse(template.render({ "s_forms":s_forms }, {"n_forms":n_forms}))
    else:
        s_forms = SignUpForm(request.POST)
        n_forms = RegForm(request.POST)
        please = request.POST.get('Information')
        print(please)
        
        if s_forms.is_valid():
            customer_new = s_forms.save()
        template = loader.get_template('SignupPage.html')
        
        return HttpResponse(template.render({ "s_forms":s_forms, "n_forms":n_forms }))

def home(request):
    name = "Fast"
    template = loader.get_template('home.html')
    return HttpResponse(template.render({"name":name}))
# Create your views here.
def base(request):
    name = "Sheridan"
    return render(request, 'BasePage.html',{"name" : name})

def dynamic(request):

    marks = 90
    grades = ["A+:90","A:80","B:70","C:60","D:50","F:less than 50"]
    html = "<i>HTML</i>"
    return render(request, "dynamic.html",{'marks':marks, "grades":grades, 'html':html} )