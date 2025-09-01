from rest_framework import serializers
from .models import Event, EventComment

class EventCommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = EventComment
        fields = ['id', 'user', 'comment_text', 'created_at']

class EventSerializer(serializers.ModelSerializer):
    comments = EventCommentSerializer(many=True, read_only=True)

    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'date', 'time', 'location', 'created_by', 'created_at', 'comments']
