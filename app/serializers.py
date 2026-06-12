
from rest_framework import serializers
from app.models import Event
from django.contrib.auth.models import User
class EventSerailizer(serializers.ModelSerializer):
    class Meta:
        model=Event
        fields='__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=('username','password','email')