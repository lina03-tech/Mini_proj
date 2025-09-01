from rest_framework import serializers
from .models import PlacementPost, PlacementApplication

class PlacementPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlacementPost
        fields = '__all__'

class PlacementApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlacementApplication
        fields = '__all__'
