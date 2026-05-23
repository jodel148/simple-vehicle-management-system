from django.contrib import admin
from .models import Vehicle
from .models import Car
from .models import Motorcyle

admin.site.register(Vehicle)
admin.site.register(Car)
admin.site.register(Motorcyle)

# Register your models here.
