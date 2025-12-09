from .models import Author,Quote
from rest_framework import serializers


class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = "__all__"


class AuthorSerializer(serializers.ModelSerializer):
    Quotes = QuoteSerializer(many=True,read_only=True)
    class Meta:
        model = Author
        fields = "__all__"