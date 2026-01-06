from django.db import models

# Create your models here.
class Registration(models.Model):
    first_name = models.CharField(max_length = 100)
    last_name = models.CharField(max_length = 100)
    email = models.EmailField(max_length = 100 , unique = True)
    password = models.CharField(max_length = 250)
    phone = models.CharField(max_length = 15)

    def __str__(self):
        return self.email