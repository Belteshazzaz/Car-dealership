from django.shortcuts import get_object_or_404, render

from .models import About, Product, ProductImage, Service, Slider

# Create your views here.
def homefunction(request):
    sliders = Slider.objects.all()
    about = About.objects.get(id=1)
    services = Service.objects.all()
    products = Product.objects.all()
    context = {
        'sliders':sliders,
        'about':about,
        'services':services,
        'products':products,
    }
    return render(request,'companyapp/index.html',context)

def product_detail(request,pk):
    product_detail = get_object_or_404(Product,pk=pk)
    product_images = product_detail.images.all()
    context = {
        'product_detail':product_detail,
        'product_images': product_images,
    }
    return render(request,'companyapp/product_detail.html',context)