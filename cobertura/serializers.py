from rest_framework import serializers
from .models import Store, CoverageZone

class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['id', 'name', 'address', 'city', 'latitude', 'longitude']

class CoverageZoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoverageZone
        fields = ['id', 'name', 'geojson']
