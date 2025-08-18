from django.contrib import admin

from .models import About, Contactform, Faq, Generalsetting, Product, Service, Slider, ProductImage, Team

class ProductImageInline(admin.TabularInline):  # Or StackedInline
    model = ProductImage
    extra = 1  # Number of empty image slots shown

class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'price', 'year', 'mileage', 'transmission')
    search_fields = ('title', 'category', 'price', 'year')
    list_filter = ('category', 'transmission', 'year')
    inlines = [ProductImageInline]  # Attach inline images

# Register your models here.
admin.site.register(Slider)
admin.site.register(About)
admin.site.register(Service)
admin.site.register(Product, ProductAdmin)
admin.site.register(Team)
admin.site.register(Faq)
admin.site.register(Contactform)
admin.site.register(Generalsetting)