from rest_framework import serializers

from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['id', 'name', 'specialization', 'city']

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError('Name must have at least 3 characters.')
        if not all(ch.isalpha() or ch in ' .' for ch in value):
            raise serializers.ValidationError('Name may contain only letters, spaces and dots.')
        return value
