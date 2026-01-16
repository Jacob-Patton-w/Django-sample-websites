from django.db import models

PRICES ={1.25:"Espresso", 3.45:"Pumpkin Spice",5.65:"Tea", 10.25:"Latte", 6.50:"Caramel Espresso", 5.75:"Americano"}

CARD_TYPES = {"Visa":"VISA", "MasterCard":"MASTERCARD","Discover":"DISCOVER", "American Express":"AMERICAN EXPRESS"}
COFFEE_TYPES ={"Dark Roast":"DARK ROAST", "Medium Roast":"MEDIUM ROAST", "Light Roast":"LIGHT ROAST"}
COFFEE_NAMES ={"Vanilla Latte":"VANILLA CREAM LATTE", "Sugar and Milk":"SUGAR AND MILK", "Black":"BLACK"}
# Create your models here.
class Coffee(models.Model):
    s_tip = models.DecimalField(blank=True, null=True, max_digits=10, decimal_places=2)
    s_type = models.CharField(max_length=20, choices=COFFEE_TYPES)
    s_style = models.CharField(max_length= 20, choices=COFFEE_NAMES)
    s_iced = models.BooleanField()
    s_price = models.DecimalField(max_digits=10, decimal_places=2, choices = PRICES, blank = False, default = None )
    s_delivery_instructions = models.CharField(blank=True, null=True,max_length= 200)
    s_special_instructions =  models.CharField(blank=True, null=True, max_length= 200)
    def __str__(self):
        return f"{self.s_type}, {self.s_style}, {self.s_price}"
class Customer(models.Model):
    s_name = models.CharField(max_length = 100)
    s_email = models.EmailField( max_length=30,blank=True, null=True, default = None)
    s_password = models.CharField(max_length =30) 
    s_location = models.CharField(max_length=40)
    s_postal_code = models.CharField(max_length = 10)
    s_phone_number = models.CharField(max_length = 15,blank=True, null=True, default = None)
    s_card_type = models.CharField(max_length = 20, choices = CARD_TYPES)
    s_order = models.ForeignKey(Coffee, on_delete=models.CASCADE)
