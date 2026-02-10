from rest_framework import serializers
from .models import (Laptop, LaptopImage, LaptopAffiliate, PerformanceSpecs,
                     DisplaySpecs, DesignSpecs, StorageSpecs, BatterySpecs,
                     GeneralSpecs)


class PerformanceSpecsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PerformanceSpecs
        fields = '__all__'


class DisplaySpecsSerializer(serializers.ModelSerializer):
    class Meta:
        model = DisplaySpecs
        fields = '__all__'


class DesignSpecsSerializer(serializers.ModelSerializer):
    class Meta:
        model = DesignSpecs
        fields = '__all__'


class StorageSpecsSerializer(serializers.ModelSerializer):
    class Meta:
        model = StorageSpecs
        fields = '__all__'


class BatterySpecsSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatterySpecs
        fields = '__all__'


class GeneralSpecsSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneralSpecs
        fields = '__all__'


class LaptopImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaptopImage
        fields = '__all__'


class LaptopAffiliateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaptopAffiliate
        fields = '__all__'


class LaptopDetailSerializer(serializers.ModelSerializer):
    performance_specs = PerformanceSpecsSerializer(read_only=True)
    display_specs = DisplaySpecsSerializer(read_only=True)
    design_specs = DesignSpecsSerializer(read_only=True)
    storage_specs = StorageSpecsSerializer(read_only=True)
    battery_specs = BatterySpecsSerializer(read_only=True)
    general_specs = GeneralSpecsSerializer(read_only=True)
    images = LaptopImageSerializer(many=True, read_only=True)
    affiliate_links = LaptopAffiliateSerializer(many=True, read_only=True)

    class Meta:
        model = Laptop
        fields = '__all__'


class LaptopListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laptop
        fields = ('id', 'name', 'brand', 'series', 'model_number', 'os', 'rating',
                  'user_rating_count', 'color', 'stock_available', 'slug')
