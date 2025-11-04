from django.contrib import admin
from .models import *

class AdminBaners(admin.ModelAdmin):
    list_display=['home_page','smart_watches','analog_watches']

class AdminProduct(admin.ModelAdmin):
    list_display=['name','catageries','brand','is_featured','kid','men','women']

class AdminCatageries(admin.ModelAdmin):
    list_display=['name']

class AdminBrand(admin.ModelAdmin):
    list_display=['name']

class AdminCustomer(admin.ModelAdmin):
    list_display=['name','phone_number']

class AdminQuery(admin.ModelAdmin):
    list_display=['email','phone_number']

class AdminCart(admin.ModelAdmin):
    list_display=['phone_number','product','image','quantity','price']


class AdminOrder(admin.ModelAdmin):
    list_display = ['phone_number', 'product', 'quantity', 'price', 'address', 'ordered_at']



# Register your models here.
admin.site.register(Product,AdminProduct)
admin.site.register(Catageries,AdminCatageries)
admin.site.register(Brand,AdminBrand)
admin.site.register(Baners,AdminBaners)
admin.site.register(Customer,AdminCustomer)
admin.site.register(Query,AdminQuery)
admin.site.register(Cart,AdminCart)
admin.site.register(Order,AdminOrder)

