from django.db import models

class Show(models.Model):
    movie_title = models.CharField(max_length=120, unique=True,default=0)
    room  = models.CharField(max_length=20, unique=True,default=0)
    price = models.DecimalField(
        max_digits=10,  # total de dígitos
        decimal_places=2,  # decimales
        default=0
    )
    available_seats = models.IntegerField(
        null=True, blank=True,default=0)

    def __str__(self):
        return self.movie_title
    
class Estado(models.TextChoices):
        RESERVED = "reservado", "Reservado"
        CONFIRMED = "confirmado", "Confirmado"
        CANCELLED = "cancelado", "Cancelado"

class Reservation(models.Model):
    show_id = models.ForeignKey(Show, on_delete=models.PROTECT, related_name="show",default=0)
    customer_name = models.CharField(max_length=120,default=0)
    seats = models.IntegerField(
        null=True, blank=True,default=0)
    status = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.RESERVED
    )
    created_at = models.DateTimeField(null=True, blank=True,default=0)

    def __str__(self):
        return f"{self.show_id.movie_title} {self.customer_name} ({self.seats})"