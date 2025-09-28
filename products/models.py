from django.db import models
from django.contrib.auth.models import User
from django.utils.text import  Truncator
# Create your models here.
class Product(models.Model): 
    CATEGORY_CHOICES = [
        ('iphone', 'iPhone'),
        ('clothes', 'Clothes'),
        ('laptop', 'Laptop'),
        ('headphones', 'Headphones'),
        ('watch', 'Smartwatch'),
    ]

    name=models.CharField(max_length=50)
    price=models.DecimalField(max_digits=10 ,decimal_places=2)
    content=models.TextField()
    image=models.ImageField(upload_to='photos/%y/%m/%d')
    exist=models.BooleanField(default=True)
    brand = models.CharField(max_length=50, blank=True)
    category = models.CharField(
    max_length=50,
    null=True,
    blank=True,
    choices=CATEGORY_CHOICES,
)
    def __str__(self):
        return self.name
    
class post(models.Model):
    product    = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="posts")
    subject    = models.CharField(max_length=255)
    content    = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="posts"
    )
    updated_at = models.DateTimeField(null=True, blank=True)
    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="updated_posts"
    )

    class Meta:
        ordering = ["-created_at"]
        
    def __str__(self): 
        truncate_subject=Truncator(  self.subject)
        return  truncate_subject(40)