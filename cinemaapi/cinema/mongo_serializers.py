from rest_framework import serializers

class Movie_catalogSerializer(serializers.Serializer):
    movie_catalog = serializers.CharField(max_length=120)
    genre = serializers.CharField(max_length=120)
    duration_min = serializers.IntegerField()
    rating = serializers.CharField(max_length=120)
    is_active = serializers.BooleanField(default=True)

class Estado:
        CREATED = "creado"
        CONFIRMED = "confirmado"
        CANCELLED = "cancerlado"
        CHECKED_IN = "checado"

        CHOICES = [
            (CREATED, "creado"),
            (CONFIRMED, "confirmado"),
            (CANCELLED, "cancerlado"),
            (CHECKED_IN, "checado"),
        ]

class Source:
        WEB = "web"
        MOBILE = "mobile"
        SYSTEM = "system"

        CHOICES = [
            (WEB, "web"),
            (MOBILE, "mobile"),
            (SYSTEM, "system"),
        ]

class Reservation_eventSerializer(serializers.Serializer):
    reservation_id = serializers.IntegerField()        # ID de Vehiculo (Postgres)
    event_type = serializers.ChoiceField(
        choices=Estado.CHOICES,
        default=Estado.CREATED
    )

    source = serializers.ChoiceField(
        choices=Source.CHOICES,
        default=Source.WEB
    )
    note = serializers.CharField(max_length=120)
    created_at = serializers.DateField(required=False)
    