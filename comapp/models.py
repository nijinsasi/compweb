from django.db import models
from django.utils import timezone
# Create your models here.
class oo(models.Model):
    name=models.CharField(max_length=50)
class uslogin(models.Model):
    name=models.CharField(max_length=50)
    username=models.CharField(max_length=50)
    image = models.FileField()
    ph=models.IntegerField()
    address=models.CharField(max_length=600)
    password=models.CharField(max_length=50)
    passwordconfirm=models.CharField(max_length=50)
    email1 = models.CharField(max_length=40)
    otp = models.CharField(max_length=20, null=True, blank=True)
class upload(models.Model):
    brand=models.CharField(max_length=40)
    model = models.CharField(max_length=40)
    specs = models.CharField(max_length=2040)
    price = models.IntegerField()
    image = models.FileField()
    secimg=models.FileField()
    thirdimg=models.FileField()
    # video = models.FileField()
    product_code=models.IntegerField()
    created_at = models.DateField(auto_now_add=True)
    category=models.CharField(max_length=50)

    def __int__(self):
        return self.product_code
class add_to_cart(models.Model):
    add_cart=models.ForeignKey(upload,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    username= models.CharField(max_length=50)
    pricecart=models.IntegerField(default=0)
class rating_comments(models.Model):
    comment=models.CharField(max_length=50)
    username=models.CharField(max_length=50)
    product_code = models.IntegerField()
    product_rating=models.IntegerField()

class wishlist(models.Model):
    add_wish_list = models.ForeignKey(upload, on_delete=models.CASCADE)
    username = models.CharField(max_length=50)
class userbuyproduct(models.Model):
    save_pr_addcart = models.ForeignKey(upload, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    username = models.CharField(max_length=50)
    price_product = models.IntegerField(default=0)
    address=models.CharField(max_length=600)
    status=models.CharField(max_length=400)
    card_name=models.CharField(max_length=400)
class admin_total(models.Model):
    total_sales=models.IntegerField(default=0)
    name_admin=models.CharField(max_length=40)

