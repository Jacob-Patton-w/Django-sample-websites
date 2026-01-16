from django.db import models
# Create your models here.
class Coffee_Category(models.Model):
    s_category_code= models.AutoField(primary_key = True)
    s_category_name = models.CharField(max_length= 40)
    s_category_info = models.CharField(max_length = 200)
    s_vendor = models.CharField(max_length = 40)
    s_date = models.DateTimeField(auto_now_add = True, blank = True)
    
    def __str__(self):
        return f"{self.s_category_code}, {self.s_category_name}"
class Coffee_Detail(models.Model):
    s_code = models.AutoField(primary_key = True)
    s_name = models.CharField(max_length = 40 )
    s_price = models.FloatField()
    s_type = models.CharField(max_length = 40)
    s_category = models.ForeignKey(Coffee_Category,  on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.s_code}, {self.s_name}"