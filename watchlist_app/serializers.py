from rest_framework import serializers

from .models import Media


class MediaSerializer(serializers.ModelSerializer):
    owner_username = serializers.SerializerMethodField()

    class Meta:
        model = Media
        fields = ['id', 'title', 'type', 'status', 'rating', 'owner', 'owner_username', 'created_at', 'updated_at']
        read_only_fields = ['id', 'owner', 'owner_username', 'created_at', 'updated_at']

    def get_owner_username(self, obj):
        return obj.owner.username if obj.owner else None
