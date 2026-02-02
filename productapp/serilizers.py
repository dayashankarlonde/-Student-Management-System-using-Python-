from rest_framework import serializers
from .models import Productlist

class productserializer(serializers.ModelSerializer):
    class Meta:
        model= Productlist
        field= '__all__'