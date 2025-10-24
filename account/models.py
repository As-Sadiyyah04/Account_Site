from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"




#from django.db import models

# Create your models here.
#class Profile(models.Model):
    #first_name = models.CharField(max_length=100, help_text="Enter your first name")
    #last_name = models.CharField(max_length=100, help_text="Enter your last name")
    #email = models.EmailField(help_text="Enter your email")
    #passwword = models.CharField(help_text="Input your password")
    #confirm_passwword = models.CharField(help_text="Confirm your password")

    #def __str__(self):
        #return f"{self.first_name} + {self.last_name}"
    
    
    #user = models.OneToOneField(User, on_delete=models.CASCADE)
    #bio = models.TextField(blank=True, null=True)
    #phone = models.CharField(max_length=15, blank=True, null=True)
    

    