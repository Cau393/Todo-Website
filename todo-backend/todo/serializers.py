from rest_framework import serializers
from .models import Todo

class TodoSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=200)
    completed = serializers.BooleanField(default=False)
    created_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        """
        Create and return a new `Todo` instance, given the validated data.
        """
        return Todo.objects.create(**validated_data)

    def update(self, m_instance, validated_data):
        """
        Update and return an existing model instace, given the validated data.
        """
        # Updating
        m_instance.title = validated_data.get('title', m_instance.title)
        m_instance.completed = validated_data.get('completed', m_instance.completed)

        # Saving
        m_instance.save()

        # Returning the model instance
        return m_instance