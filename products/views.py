from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import (Laptop, LaptopImage, LaptopAffiliate, PerformanceSpecs,
                     DisplaySpecs, DesignSpecs, StorageSpecs, BatterySpecs,
                     GeneralSpecs)
from .serializers import (
    LaptopListSerializer, LaptopDetailSerializer, PerformanceSpecsSerializer,
    DisplaySpecsSerializer, DesignSpecsSerializer, StorageSpecsSerializer,
    BatterySpecsSerializer, GeneralSpecsSerializer, LaptopImageSerializer,
    LaptopAffiliateSerializer
)



class LaptopViewSet(viewsets.ModelViewSet):
    queryset = Laptop.objects.all()

    @action(
        detail=False,
        methods=['get'],
        url_path='filter',
        description="Filter and sort laptops by brand, price, and specifications. Supports AJAX-based filters and sorting options: low to high, high to low, popular, trending."
    )
    def filter(self, request):
        queryset = self.get_queryset()
        brand = request.query_params.get('brand')
        min_price = request.query_params.get('min_price')
        max_price = request.query_params.get('max_price')
        sort = request.query_params.get('sort')

        # Filter by brand
        if brand:
            queryset = queryset.filter(brand__iexact=brand)

        # Filter by price (using affiliate price if available)
        if min_price or max_price:
            queryset = queryset.filter(affiliate_links__price__isnull=False)
            if min_price:
                queryset = queryset.filter(affiliate_links__price__gte=min_price)
            if max_price:
                queryset = queryset.filter(affiliate_links__price__lte=max_price)
            queryset = queryset.distinct()

        # Example: filter by RAM (specification)
        ram = request.query_params.get('ram')
        if ram:
            queryset = queryset.filter(performance_specs__ram__icontains=ram)

        # Sorting
        if sort == 'low_to_high':
            queryset = queryset.order_by('affiliate_links__price')
        elif sort == 'high_to_low':
            queryset = queryset.order_by('-affiliate_links__price')
        elif sort == 'popular':
            queryset = queryset.order_by('-user_rating_count')
        elif sort == 'trending':
            queryset = queryset.order_by('-rating')

        page = self.paginate_queryset(queryset.distinct())
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset.distinct(), many=True)
        return Response(serializer.data)

    def get_serializer_class(self):
        # Always use detail serializer for retrieve and by_slug
        if self.action in ['retrieve', 'by_slug']:
            return LaptopDetailSerializer
        return LaptopListSerializer

    @action(
        detail=False,
        methods=['get'],
        url_path='by-slug/(?P<slug>[^/.]+)',
        description="Retrieve a laptop and all related specs by its slug."
    )
    def by_slug(self, request, slug=None):
        try:
            laptop = Laptop.objects.get(slug=slug)
        except Laptop.DoesNotExist:
            return Response({'detail': 'Not found.'}, status=404)
        serializer = self.get_serializer(laptop)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def performance_specs(self, request, pk=None):
        laptop = self.get_object()
        specs = laptop.performance_specs
        serializer = PerformanceSpecsSerializer(specs)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def display_specs(self, request, pk=None):
        laptop = self.get_object()
        specs = laptop.display_specs
        serializer = DisplaySpecsSerializer(specs)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def design_specs(self, request, pk=None):
        laptop = self.get_object()
        specs = laptop.design_specs
        serializer = DesignSpecsSerializer(specs)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def storage_specs(self, request, pk=None):
        laptop = self.get_object()
        specs = laptop.storage_specs
        serializer = StorageSpecsSerializer(specs)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def battery_specs(self, request, pk=None):
        laptop = self.get_object()
        specs = laptop.battery_specs
        serializer = BatterySpecsSerializer(specs)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def general_specs(self, request, pk=None):
        laptop = self.get_object()
        specs = laptop.general_specs
        serializer = GeneralSpecsSerializer(specs)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def images(self, request, pk=None):
        laptop = self.get_object()
        images = laptop.images.all()
        serializer = LaptopImageSerializer(images, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def affiliate_links(self, request, pk=None):
        laptop = self.get_object()
        links = laptop.affiliate_links.all()
        serializer = LaptopAffiliateSerializer(links, many=True)
        return Response(serializer.data)


class PerformanceSpecsViewSet(viewsets.ModelViewSet):
    queryset = PerformanceSpecs.objects.all()
    serializer_class = PerformanceSpecsSerializer


class DisplaySpecsViewSet(viewsets.ModelViewSet):
    queryset = DisplaySpecs.objects.all()
    serializer_class = DisplaySpecsSerializer


class DesignSpecsViewSet(viewsets.ModelViewSet):
    queryset = DesignSpecs.objects.all()
    serializer_class = DesignSpecsSerializer


class StorageSpecsViewSet(viewsets.ModelViewSet):
    queryset = StorageSpecs.objects.all()
    serializer_class = StorageSpecsSerializer


class BatterySpecsViewSet(viewsets.ModelViewSet):
    queryset = BatterySpecs.objects.all()
    serializer_class = BatterySpecsSerializer


class GeneralSpecsViewSet(viewsets.ModelViewSet):
    queryset = GeneralSpecs.objects.all()
    serializer_class = GeneralSpecsSerializer


class LaptopImageViewSet(viewsets.ModelViewSet):
    queryset = LaptopImage.objects.all()
    serializer_class = LaptopImageSerializer


class LaptopAffiliateViewSet(viewsets.ModelViewSet):
    queryset = LaptopAffiliate.objects.all()
    serializer_class = LaptopAffiliateSerializer

