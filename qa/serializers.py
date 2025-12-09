from rest_framework import serializers
from .models import FAQ, Interaction


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ['id', 'question', 'answer', 'category']


class InteractionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interaction
        fields = ['id', 'user_question', 'retrieved_faqs', 'ai_answer', 'created_at']