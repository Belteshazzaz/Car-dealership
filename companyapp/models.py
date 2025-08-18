from django.db import models

# Create your models here.
class Slider(models.Model):
    title = models.CharField(max_length=200, default='')
    description = models.TextField(max_length=500, default='')
    image = models.ImageField(upload_to='image_slider')
    
    def __str__(self):
        return self.title
    
class About(models.Model):
    title = models.CharField(max_length=200, default='')
    image1 = models.ImageField(upload_to='image1_about', null=True, blank=True)
    description = models.TextField(max_length=600, default='')
    short_description1 = models.TextField(max_length=600, default='')
    title_headline1 = models.CharField(max_length=100, default='')
    title_headline2 = models.CharField(max_length=100, default='')
    title_headline3 = models.CharField(max_length=100, default='')
    short_description2 = models.TextField(max_length=600, default='')
    image2 = models.ImageField(upload_to='image2_about', null=True, blank=True)
    video = models.CharField(max_length=100, default='')
    
    def __str__(self):
        return self.title
    
class Service(models.Model):
    icon_service = models.CharField(max_length=100, default='')
    title = models.CharField(max_length=100, default='')
    description = models.TextField(max_length=300, default='')
    speed = models.CharField(max_length=100, default='')
    
    def __str__(self):
        return self.title
    
class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Saloon', 'Saloon'),
        ('SUV', 'SUV'),
        ('Truck', 'Truck'),
        ('Coupe', 'Coupe'),
        ('Convertible', 'Convertible'),
        ('Wagon', 'Wagon'),
    ]

    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES, default='Saloon')
    title = models.CharField(max_length=100, default='')
    short_description = models.TextField(max_length=200, default='')
    description = models.TextField(max_length=500, default='')
    main_image = models.ImageField(upload_to='image_product')
    price = models.CharField(max_length=50, default='')
    year = models.CharField(max_length=50, default='')
    mileage = models.CharField(max_length=20, default='')
    transmission = models.CharField(max_length=50, default='Automatic')
    
    
    def __str__(self):
        return self.title
    
class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='image_product_gallery')
    
    def __str__(self):
        return f"{self.product.title} - Image"
    
class Team(models.Model):
    fullname = models.CharField(max_length=100, default='')
    role_company = models.CharField(max_length=100, default='')
    image = models.ImageField(upload_to='image_team')
    urlx = models.CharField(max_length=100, default='')
    urlfacebook = models.CharField(max_length=100, default='')
    urlinstagram = models.CharField(max_length=100, default='')
    urllinkedin = models.CharField(max_length=100, default='')
    speed = models.TextField(max_length=100, default='')
    
    def __str__(self):
        return self.fullname
    
class Faq(models.Model):
    question = models.CharField(max_length=200, default='')
    reply = models.TextField(max_length=1000, default='')
    speed = models.CharField(max_length=100, default='')
    
    def __str__(self):
        return self.question
    
class Contactform(models.Model):
    name = models.CharField(max_length=100, default='')
    email = models.EmailField()
    subject = models.CharField(max_length=200, default='')
    message = models.TextField()
    date_message = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return self.email
    
class Generalsetting(models.Model):
    favicon = models.ImageField(upload_to='image_favicon', null=True, blank=True)
    logo = models.ImageField(upload_to='image_logo', null=True, blank=True)
    companyname = models.CharField(max_length=100, default='')
    email1 = models.EmailField()
    email2 = models.EmailField()
    phone = models.CharField(max_length=100, default='')
    address = models.CharField(max_length=200, default='')
    urlinstagram = models.CharField(max_length=100, default='')
    
    def __str__(self):
        return self.companyname