from django.db import models

# Create your models here.
class employer(models.Model):
    employer_id = models.BigAutoField(primary_key=True)
    firt_name = models.CharField(max_length=150,blank=False, null=False)
    last_name = models.CharField(max_length=150,blank=False, null=False)
    email = models.EmailField(max_length=150, blank=False, null=False, unique=True)
    password = models.CharField(max_length=20,null=False)
    phone = models.CharField(max_length=11, null=True, blank=True)
    joined_date = models.DateField(null=True)

    def __str__(self):
        return f"{self.firt_name} {self.last_name}"