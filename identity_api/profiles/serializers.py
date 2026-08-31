from rest_framework import serializers
from .models import *


class AdminSerializer(serializers.ModelSerializer):

    class Meta:
        model=AdministrativeProfile
        fields="__all__"



class ClinicalSerializer(serializers.ModelSerializer):

    class Meta:
        model=ClinicalProfile
        fields="__all__"



class ResearchSerializer(serializers.ModelSerializer):

    class Meta:
        model=ResearchProfile
        fields="__all__"