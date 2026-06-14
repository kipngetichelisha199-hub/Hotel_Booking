from django.db import models
from django.contrib.auth.models import User

# Profile model - kuongeza is_landlord kwa User
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_landlord = models.BooleanField(default=False)
    phone = models.CharField(max_length=15)
    
    def __str__(self):
        return f"{self.user.username} - Landlord: {self.is_landlord}"

# House model - details za nyumba
class House(models.Model):
    landlord = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    bedrooms = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='houses/')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Booking(models.Model):
    house = models.ForeignKey(House, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    customer_phone = models.CharField(max_length=15)
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.customer_name} - {self.house.title}"