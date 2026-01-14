from django.contrib import admin
from .models import oo
from .models import *
# Register your models here.
admin.site.register(oo)
admin.site.register(uslogin)
admin.site.register(upload)
admin.site.register(add_to_cart)
admin.site.register(rating_comments)
admin.site.register(wishlist)

admin.site.register(userbuyproduct)
admin.site.register(admin_total)