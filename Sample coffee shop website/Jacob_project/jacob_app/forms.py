from django.forms import ModelForm
from django import forms
from .models import Coffee, Customer
import datetime
class CustomerForm(ModelForm):
    class Meta:
        CHOICES = {"Visa":"VISA", "MasterCard":"MASTERCARD","Discover":"DISCOVER", "American Express":"AMERICAN EXPRESS"}
        
        model = Customer
        s_name= forms.CharField(label="Name*: ", widget = forms.TextInput),
        s_email= forms.EmailField(widget=forms.EmailInput(attrs = {"placeholder":"yourname123@website.com"}), label = "Email: ", required=False), 
        s_phone_number= forms.CharField(label = "Phone Number:",widget=forms.TextInput(attrs={"type": "tel"}), required = False),
        s_location= forms.CharField(label = "Address*: ", widget = forms.TextInput, required = True),
        s_postal_code= forms.CharField(label = "Postal Code*: ", initial ='A1A1A1', required = True, widget = forms.TextInput(), max_length =6),
        s_password= forms.CharField(widget=forms.PasswordInput(attrs={'class': 'input-text with-border', 'placeholder': 'password'}))
        s_card_type=forms.ChoiceField(label="Card Type*", widget = forms.RadioSelect,choices = CHOICES, required = True)
        fields = ["s_name","s_email","s_phone_number","s_location","s_postal_code","s_password","s_card_type"]
        labels = {"s_name":"Name*","s_email":"Email:","s_phone_number":"Phone Number:","s_location":"Address*","s_postal_code":"Postal Code*:","s_password":"Password*:","s_card_type":"Card Type*:"}
        widgets = {
            's_password': forms.PasswordInput(attrs={'placeholder': 'Enter your password'}),
            's_email':forms.EmailInput(attrs={"placeholder":"yourname123@website.com"}),
            's_phone_number':forms.TextInput(attrs={"type": "tel", 'placeholder':"111-111-1111"})
        }
        """widgets = {
             "s_name" : forms.TextInput(),
        "s_email" : forms.EmailInput(attrs = {"placeholder":"yourname123@website.com"}), 
        "s_phone_number" :forms.TextInput(attrs={"type": "tel"}),
        "s_location" : forms.TextInput(),
        "s_postal_code" : forms.TextInput(),
        "s_password" : forms.PasswordInput(attrs={"placeholder":"Password"}),#,attrs={'oninput':"ValidatePWD()", "id":"password"}),
        "s_card_type":forms.RadioSelect()}"""

        """ widgets = {
             "s_name" : forms.CharField(label="Name*: ", widget = forms.TextInput),
        "s_email" : forms.CharField(widget=forms.EmailField(attrs = {"placeholder":"yourname123@website.com"}), label = "Email: "), 
        "s_phone_number" : forms.CharField(label = "Phone Number:",widget=forms.TextInput(attrs={"type": "tel"}), required = False),
        "s_location" : forms.CharField(label = "Address*: ", widget = forms.TextInput, required = True),
        "s_postal_code" : forms.CharField(label = "Postal Code*: ", initial ='A1A1A1', required = True, widget = forms.TextInput(), max_length =6),
        "s_password" : forms.CharField(label = "Password: ", widget=forms.PasswordInput(attrs={"placeholder":"Password"})),#,attrs={'oninput':"ValidatePWD()", "id":"password"}),
        "s_card_type":forms.ChoiceField(label="Card Type*", widget = forms.RadioSelect,choices = CHOICES, required = True)}
"""
class CoffeeForm(ModelForm):
    class Meta:
        COFFEE_TYPES ={"Dark Roast":"DARK ROAST", "Medium Roast":"MEDIUM ROAST", "Light Roast":"LIGHT ROAST"}
        COFFEE_NAMES ={"Vanilla Latte":"VANILLA CREAM LATTE", "sugar and milk":"SUGAR and milk", "Black":"BLACK"}
        model = Coffee
        s_tip = forms.DecimalField( widget = forms.NumberInput(attrs = {"placeholder":"1.50","min":"0"}), label = "Tip: ", decimal_places=2, required = False),
        s_type = forms.ChoiceField(widget = forms.CheckboxInput(), choices = COFFEE_TYPES, label = "Select Roast Level*: ", required=True),
        s_style = forms.ChoiceField(widget = forms.SelectMultiple(), choices=COFFEE_NAMES, label = "Please Select Coffee*: ", required = True),
        s_iced = forms.BooleanField(label = "Would you like the coffee iced?: ", required = False),
        s_delivery_instructions = forms.CharField(label = "Please enter Delivery instructions: ", required = False, widget = forms.Textarea(attrs={'rows':3})),
        s_special_instructions =  forms.CharField(label = "Please enter special instructions for barista: ", required = False, widget = forms.Textarea(attrs={'rows':3})),
        s_price = forms.ChoiceField(required = True, )
        fields = ["s_tip", "s_type", "s_style", "s_iced", "s_price","s_delivery_instructions", "s_special_instructions"]

        labels = {
    "s_tip": "Tip: ",  
    "s_type": "Select Roast Level*: ",  
    "s_style": "Please Select Coffee*: ",  
    "s_iced": "Would you like the coffee iced?*: ",  
    "s_delivery_instructions": "Please enter Delivery instructions: ",  
    "s_special_instructions": "Please enter special instructions for barista: "
    ,"s_price":"Please select a drink*"
    }
        widgets = {
            's_price': forms.RadioSelect()
        }
class RegForm(forms.Form):
    SATISFY= {"Excellent":"Excellent", "Satisfactory":"Satisfactory","Bad":"Bad"}
    SUMTIN = {"Option 1":"1", "Option 2":"2", "Option 3":"3", "Option 4":"4"}
    date = forms.DateField(label ="Pick a date")
    file = forms.FileField(label = "Please Enter your Drivers license")
    choice = forms.ChoiceField(label = "Radio preference", widget = forms.RadioSelect(), choices = SUMTIN)
    comment = forms.CharField(label = "Comment:", widget = forms.Textarea())
    satisfy = forms.ChoiceField(label ="Rating:", choices = SATISFY)
    
class OtherForm(forms.Form):
    SATISFY= {"Excellent Service":"Excellent Service","Exellect Taste":"Exellect Taste", "On Time":"On Time"}
    preferred_name = forms.CharField(label = "Which name would you like us to write on the cup", max_length = 40, required = False)
    latte_art = forms.CharField( label="Describe your latte art if applicable", max_length=200,required=False,widget=forms.Textarea(attrs={'placeholder': 'Beautiful Latte Art'}))
    review = forms.CharField(label="Leave us a review, tell us how we did:",max_length=300,required=False, widget=forms.Textarea(attrs={'placeholder': 'Review'}) )
    date = forms.DateField(label ="Pick a date*", required = True, widget=forms.DateInput(attrs={'type':'date'}))
    file = forms.FileField(label="Upload a picture of your driver's license*", required = True)
    payment_instructions = forms.CharField(label="Write payment instructions (if any)",required=False,widget=forms.Textarea(attrs={'rows': 5, 'cols': 40}))
    satisfy = forms.ChoiceField(label ="Leave us a Complement:", widget = forms.CheckboxSelectMultiple(), choices = SATISFY, required =  False)