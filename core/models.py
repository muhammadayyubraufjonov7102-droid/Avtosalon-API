from django.db import models

class Car(models.Model):
    brand = models.CharField(max_length=100)    
    model = models.CharField(max_length=100)     
    year = models.IntegerField()                  
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )                                            
    color = models.CharField(max_length=50)      
    is_new = models.BooleanField(default=True)    

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"