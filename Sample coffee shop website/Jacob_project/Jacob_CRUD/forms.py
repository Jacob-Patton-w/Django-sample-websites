from django.forms import ModelForm
from django import forms
from .models import *
class Coffee_Detail_Form(ModelForm):
    class Meta:
        model = Coffee_Detail
        fields = "__all__"
        exclude = ["s_category"]
class Coffee_Category_Form(ModelForm):
    class Meta:
        model = Coffee_Category
        fields = "__all__"
class Category_Select(forms.Form):
    s_category = forms.ModelChoiceField(queryset=Coffee_Category.objects.all(),required=False,  label="S category (Leave blank to create a new one)")        
class Get_Info(forms.Form):
    select_name = forms.CharField(label = "Enter the Detail Name you wish to search for", max_length = 40, required = False)
    select_id = forms.IntegerField(label = "Enter the Detail Code you wish to search for", required = False)
    select_category_id = forms.IntegerField(label = "Enter the Category Code you wish to search for", required = False)
    select_category_name = forms.CharField(label = "Enter the Category Name you wish to search for", max_length = 40, required = False)

class Update_Detail(forms.Form):
    CATEGORIES = {Category:f"{Category}" for Category in Coffee_Category.objects.all()}
    code = forms.IntegerField(required = False)
    name = forms.CharField(max_length = 40,required = False)
    price = forms.FloatField(required = False)
    type = forms.CharField(max_length = 40,required = False)
    category =  s_category = forms.ModelChoiceField(queryset=Coffee_Category.objects.all(),required=False)
class Expensive(forms.Form):
    price = forms.FloatField()    
class Update_Category(forms.Form):
    category_code = forms.IntegerField(required = False)
    category_name = forms.CharField(max_length = 40, required = False)
    category_info = forms.CharField(max_length=200, widget=forms.Textarea(attrs={'placeholder': 'info'}), required = False)
    vendor =forms.CharField(max_length = 40, required = False) 
    date = forms.DateTimeField(required = False)
