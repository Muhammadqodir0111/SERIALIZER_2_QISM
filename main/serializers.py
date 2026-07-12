from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import Mijoz, Buyurtma

class MijozSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mijoz
        fields = ["id", "ism", "telefon"]

class BuyurtmaSerializer(serializers.ModelSerializer):
    mahsulot_nomi = serializers.CharField(
        validators=[UniqueValidator(queryset=Buyurtma.objects.all(), message="Bu mahsulot nomi band")]
    )
    yaratilgan_vaqt = serializers.DateTimeField(read_only=True)
    mijoz_kod = serializers.CharField(write_only=True, required=False)
    mijoz_ismi = serializers.SerializerMethodField()
    mijoz = MijozSerializer()

    class Meta:
        model = Buyurtma
        fields = ["id", "mijoz", "mahsulot_nomi", "narx", "chegirma_narx",
                  "miqdor", "yaratilgan_vaqt", "mijoz_kod", "mijoz_ismi"]

    def get_mijoz_ismi(self, obj):
        return obj.mijoz.ism

    def validate_narx(self, value):
        if value <= 0:
            raise serializers.ValidationError("Narx 0 dan katta bo'lsin")
        return value

    def validate_miqdor(self, value):
        if value <= 0 or value > 100:
            raise serializers.ValidationError("Miqdor 1 dan 100 gacha bo'lsin")
        return value

    def validate(self, data):
        if data["chegirma_narx"] > data["narx"]:
            raise serializers.ValidationError("Chegirma narxi asl narxdan katta bo'lmasin")
        return data

    def create(self, validated_data):
        mijoz_data = validated_data.pop("mijoz")
        validated_data.pop("mijoz_kod", None)
        mijoz, created = Mijoz.objects.get_or_create(**mijoz_data)
        return Buyurtma.objects.create(mijoz=mijoz, **validated_data)

    def update(self, instance, validated_data):
        mijoz_data = validated_data.pop("mijoz", None)
        validated_data.pop("mijoz_kod", None)
        if mijoz_data:
            for key, value in mijoz_data.items():
                setattr(instance.mijoz, key, value)
            instance.mijoz.save()
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

class MijozDetailSerializer(serializers.ModelSerializer):
    buyurtmalar = BuyurtmaSerializer(many=True, read_only=True)

    class Meta:
        model = Mijoz
        fields = ["id", "ism", "telefon", "buyurtmalar"]