from django.db import models
from django.conf import settings

class Car(models.Model):
    """
    Car model for Car Rental Website
    """

    # ------------------------
    # Ownership
    # ------------------------
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Links to Accounts (User)
        on_delete=models.CASCADE,
        related_name='cars'  # Allows: user.cars.all()
    )

    # ------------------------
    # Basic Car Info
    # ------------------------
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    color = models.CharField(max_length=50, blank=True, null=True)
    license_plate = models.CharField(max_length=20, unique=True)
    image = models.ImageField(upload_to='cars/', blank=True, null=True)

    # ------------------------
    # Technical Specs
    # ------------------------
    engine_type = models.CharField(max_length=50, blank=True, null=True)
    transmission = models.CharField(
        max_length=50,
        choices=(('manual', 'Manual'), ('automatic', 'Automatic')),
        default='manual'
    )
    seating_capacity = models.IntegerField(default=4)
    mileage = models.FloatField(blank=True, null=True)

    # ------------------------
    # Rental Info
    # ------------------------
    price_per_month = models.DecimalField(max_digits=10, decimal_places=2)
    availability_status = models.BooleanField(default=True)
    location = models.CharField(max_length=100)

    # ------------------------
    # Metadata
    # ------------------------
    date_created = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"