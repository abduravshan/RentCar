from django.db import models

class Car(models.Model):
    name = models.CharField(max_length=255)
    price_per_day = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return self.name


class CarImage(models.Model):
    car = models.ForeignKey(Car, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="cars/")

    def __str__(self):
        return f"Image for {self.car.name}"