from django.shortcuts import render,redirect
from .models import *
from .forms import *
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
@login_required
def Logout(request):
  return render(request, "Jacob_Logout.html")
# Create your views here.
def BasePage(request):
  #Jacob Patton 991726430
  return render(request,"Jacob_Crud_Base.html")
def DevInfo(request):
   #Jacob Patton 991726430

  Category = Coffee_Category.objects.all()
  Detail = Coffee_Detail.objects.all()
  return render(request, "Jacob_DevInfo.html", { "Category":Category, "Detail":Detail})
def FindExpensive(request):
   #Jacob Patton 991726430
  exp_arr = None
  exp_form = Expensive(request.POST or None)
  if (request.POST and exp_form.is_valid()):
    print(f"{type(exp_form.cleaned_data["price"])}")
    exp_arr = Coffee_Detail.objects.filter(s_price__gt = exp_form.cleaned_data["price"])
  return render(request, "Jacob_FindExpensive.html",{"exp_arr":exp_arr, "exp_form":exp_form} )
def ModelSearch(request):
   #Jacob Patton 991726430
  dn = None
  cn = None
  dc = None
  cc = None
  a = None
  b=None
  c=None
  d = None
  temp = request.path.split('/')[2]
  dat = Get_Info(request.POST or None)
  if(request.POST and dat.is_valid()):
    a = dat.cleaned_data["select_name"]
    b = dat.cleaned_data["select_id"]
    c = dat.cleaned_data["select_category_id"]
    d = dat.cleaned_data["select_category_name"]
    if(a):
      dn = Coffee_Detail.objects.filter(s_name = a)
    if(b):
      dc = Coffee_Detail.objects.filter(s_code = b)
    if(d):
      cn = Coffee_Category.objects.filter(s_category_name = d)
    if(c):
      cc = Coffee_Category.objects.filter(s_category_code = c)
  return render(request, f"Jacob_{temp}.html", {"dat":dat, "dn":dn, "dc":dc, "cn":cn, "cc":cc})
def GetAllInfo(request):
   #Jacob Patton 991726430
  Category = Coffee_Category.objects.all()
  Detail = Coffee_Detail.objects.all()
  return render(request, "Jacob_GetAllInfo.html", {"Category":Category, "Detail":Detail})
def ModelCreation(request):
   #Jacob Patton 991726430
  form1 = Coffee_Detail_Form(request.POST or None)
  form2 = Coffee_Category_Form(request.POST or None)
  form3 = Category_Select(request.POST or None)
  price = 0.0
  success = ""
  if request.POST:
    if form1.is_valid() and form2.is_valid() and form3.is_valid():
      category = form2.save()
      price = form1.cleaned_data["s_price"]
      price = round(price, 2)
      detail = form1.save(commit = False)
      if(form3.cleaned_data["s_category"]):
        detail.s_category = form3.cleaned_data["s_category"]
      else:
        detail.s_category = category
      
      detail.s_price = price
      detail.save()
      
      success = f"Successfully added {detail}, {category}"
  return render(request, "Jacob_ModelCreation.html", {"form1":form1, "form2":form2, "form3":form3, "success":success})
@login_required
def deleteD(request, s_code):
   #Jacob Patton 991726430
  detail = Coffee_Detail.objects.get(s_code = s_code)
  detail.delete()
  return redirect("/CRUD/ModelDeletion")
@login_required
def deleteC(request, s_category_code):
   #Jacob Patton 991726430
  category = Coffee_Category.objects.get(s_category_code = s_category_code)
  category.delete()
  return redirect("/CRUD/ModelDeletion")

def editD(request, s_code):
   #Jacob Patton 991726430
  obj = Coffee_Detail.objects.get(s_code = s_code)
  form = Update_Detail(request.POST or None)
  if(request.POST and form.is_valid()):
    if (form.cleaned_data["code"]): obj.s_code = form.cleaned_data["code"] 
    if (form.cleaned_data["name"]): obj.s_name = form.cleaned_data["name"]
    if (form.cleaned_data["price"]):obj.s_price = form.cleaned_data["price"]
    if (form.cleaned_data["type"]):obj.s_type = form.cleaned_data["type"]
    if (form.cleaned_data["category"]):obj.s_category = form.cleaned_data["category"]
    obj.save()
    redirect("/CRUD/ModelUpdating")
  return render(request, "Jacob_UpdateFormD.html", {"obj":obj, "form":form})

def editC(request, s_category_code):
   #Jacob Patton 991726430
  obj = Coffee_Category.objects.get(s_category_code = s_category_code)
  form = Update_Category(request.POST or None)
  if(request.POST and form.is_valid()):
    if (form.cleaned_data["category_name"]):obj.s_category_name = form.cleaned_data["category_name"]
    if (form.cleaned_data["category_code"]): obj.s_category_code = form.cleaned_data["category_code"]
    if (form.cleaned_data["category_info"]): obj.s_category_info = form.cleaned_data["category_info"]
    if (form.cleaned_data["vendor"]):obj.s_vendor = form.cleaned_data["vendor"]
    if (form.cleaned_data["date"]):obj.s_date = form.cleaned_data["date"]
    obj.save()
    redirect("/CRUD/ModelUpdating")
  return render(request, "Jacob_UpdateFormC.html", {"obj":obj, "form":form})
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user) # Creates session
            return redirect("/CRUD/LoginInfo") # Redirect to a protected view
        else:
            return render(request, "Jacob_login.html", {"error": "Invalid credentials"})
    return render(request, "Jacob_login.html")
@login_required
def logout_view(request):
    logout(request) # Destroys session
    return redirect("/CRUD/login")