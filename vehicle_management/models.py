from django.db import models

class Vehicle(models.Model):
    brand = models.CharField()
    price = models.FloatField()

    def vehicle_info(self):
        return f"{self.brand} costs {self.price}"
    
class Car(Vehicle):
    doors = models.IntegerField()

    def vehicle_info(self):
        return f"{self.brand} with {self.doors} doors costs {self.price}"
    
class Motorcyle(Vehicle):
    helmet_include = models.BooleanField()
    
    def vehicle_info(self):
        return f"{self.brand} motorcyle costs {self.price}"



# Create your models here.
