from rest_framework import serializers
from ..models import Team

class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = '__all__'  # or specify the fields you want to include, e.g., ['id', 'name', 'members']