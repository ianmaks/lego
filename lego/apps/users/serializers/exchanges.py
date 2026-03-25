from lego.apps.emojis.serializers import EmojiSerializer
from rest_framework import exceptions, serializers
from lego.apps.users.models import Country, Exchange, University

class CountrySerializer(serializers.ModelSerializer):
    emoji = EmojiSerializer()

    class Meta:
        model = Country
        fields = ["name", "emoji"]

class UniversitySerializer(serializers.ModelSerializer):
    country = CountrySerializer()

    class Meta:
        model = University
        fields = ["name", "country"]

class ExchangeSerializer(serializers.ModelSerializer):
    university = UniversitySerializer()

    class Meta:
        model = Exchange
        fields = ["student", "university", "semester", "year"]
        
class PublicExchangeSerializer(serializers.ModelSerializer):
    university = UniversitySerializer()
    student = serializers.SerializerMethodField()

    class Meta:
        model = Exchange
        fields = ["student", "university", "semester", "year"]
        
