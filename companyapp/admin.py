from django.contrib import admin

from .models import About, Product, Service, Slider

# Register your models here.
admin.site.register(Slider)
admin.site.register(About)
admin.site.register(Service)
admin.site.register(Product)