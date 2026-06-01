from django.db import models


class Customer(models.Model):
    name = models.CharField(max_length=255)
    reference = models.CharField(max_length=100, blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Location(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='locations')
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.customer.name})"


class WaterPoint(models.Model):
    location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='water_points')
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=100, choices=[
        ('operational', 'Operational'),
        ('maintenance', 'Maintenance'),
        ('offline', 'Offline'),
    ], default='operational')
    last_reported = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} @ {self.location.name}"
