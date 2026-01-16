from django.forms import ModelForm
from django import forms
from .models import Customers
class SignUpForm(forms.ModelForm):
    class Meta:
        model = Customers
        fields = "__all__"
class RegForm(forms.Form):
    SATISFY= {"Excellent":"Excellent", "Satisfactory":"Satisfactory","Bad":"Bad"}
    SUMTIN = {"Option 1":"1", "Option 2":"2", "Option 3":"3", "Option 4":"4"}
    date = forms.DateField(label ="Pick a date", widget = forms.DateInput(attrs={'type':'date'}))
    file = forms.FileField(label = "Please Enter your Drivers license")
    choice = forms.ChoiceField(label = "Radio preference", widget = forms.RadioSelect(), choices = SUMTIN)
    comment = forms.CharField(label = "Comment:", widget = forms.Textarea())
    satisfy = forms.ChoiceField(label ="Rating:", choices = SATISFY)
   