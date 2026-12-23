from rest_framework import serializers

from .models import City, House, Street


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ["id", "name"]


class StreetSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)

    class Meta:
        model = Street
        fields = ["id", "name", "city"]


class AddressSerializer(serializers.ModelSerializer):
    city = serializers.CharField(source="street.city.name", read_only=True)
    address = serializers.CharField(source="street.name", read_only=True)
    house_number = serializers.CharField(source="number", read_only=True)
    full_address = serializers.SerializerMethodField()

    class Meta:
        model = House
        fields = ["id", "city", "address", "house_number", "full_address"]

    def get_full_address(self, obj):
        return f"г. {obj.street.city.name}, {obj.street.name}, д. {obj.number}"
