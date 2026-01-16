from django.db import models

# Create your models here.
# Create your models here.
class Customers(models.Model):
    c_name = models.CharField(max_length=100)
    c_email=models.EmailField()
    def __str__(self):
        return f"{self.c_name}, {self.c_email}"