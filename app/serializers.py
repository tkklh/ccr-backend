from rest_framework import serializers
from .models import User, Request

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'role', 'department', 'position', 'phone']

class RequestSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.get_full_name', read_only=True)

    class Meta:
        model = Request
        fields = '__all__'
        read_only_fields = ['author', 'status', 'created_at']
