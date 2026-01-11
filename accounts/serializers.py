from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        max_length=68, min_length=6, write_only=True, required=True)
    password2 = serializers.CharField(
        max_length=68, min_length=6, write_only=True, required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password", "password2", "role")
        extra_kwargs = {
            "password": {"write_only": True},
        }

    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError(
                {"password": "Passwords must match"})
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        validated_data["role"] = "student"
        user = User.objects.create_user(**validated_data)
        return user
