from django.contrib import admin
from .models import *
# Register your models here.
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["s_name", "s_email", "s_location"]

admin.site.register(Coffee )
admin.site.register(Customer, CustomerAdmin)
