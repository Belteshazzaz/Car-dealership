from django.utils import timezone
from django.shortcuts import get_object_or_404, redirect, render

from .models import About, Contactform, Faq, Generalsetting, Product, ProductImage, Service, Slider, Team

# Create your views here.
def homefunction(request):
    sliders = Slider.objects.all()
    about = About.objects.get(id=1)
    services = Service.objects.all()
    products = Product.objects.all()
    teams = Team.objects.all()
    faqs = Faq.objects.all()
    generalsetting = Generalsetting.objects.get(id=1)
    context = {
        'sliders':sliders,
        'about':about,
        'services':services,
        'products':products,
        'teams':teams,
        'faqs':faqs,
        'generalsetting':generalsetting,
    }
    return render(request,'companyapp/index.html',context)

def product_detail(request,pk):
    product_detail = get_object_or_404(Product,pk=pk)
    product_images = product_detail.images.all()
    generalsetting = Generalsetting.objects.get(id=1)
    
    context = {
        'product_detail':product_detail,
        'product_images': product_images,
        'generalsetting': generalsetting,
    }
    return render(request,'companyapp/product_detail.html',context)

def contact_f(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        Contactform.objects.create(
            name = name,
            email = email,
            subject = subject,
            message = message,
            date_message = timezone.now()
        )
        
    return redirect('home')