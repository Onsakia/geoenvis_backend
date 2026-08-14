"""
API views.

Endpoints:
    GET  /api/v1/offices/                  list offices
    GET  /api/v1/offices/nearby/           ?lat=&lng=&radius_km=
    GET  /api/v1/services/
    GET  /api/v1/sectors/
    GET  /api/v1/categories/               project categories (drives map legend)
    GET  /api/v1/region-blocs/
    GET  /api/v1/projects/
    GET  /api/v1/projects/featured/
    GET  /api/v1/staff/
    GET  /api/v1/stakeholders/
    GET  /api/v1/stats/
    GET  /api/v1/dashboard/                combined payload for the SPA
    POST /api/v1/contact/                  submit a contact message
"""
from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D
from django.db.models import Count
from rest_framework import generics, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    ContactMessage, Office, Project, ProjectCategory, RegionBloc,
    Sector, Service, StaffMember, Stakeholder, Stat,
)
from .serializers import (
    ContactMessageSerializer, OfficeSerializer, ProjectCategorySerializer,
    ProjectSerializer, RegionBlocSerializer, SectorSerializer,
    ServiceSerializer, StaffMemberSerializer, StakeholderSerializer,
    StatSerializer,
)


class OfficeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Office.objects.select_related('region_bloc').all()
    serializer_class = OfficeSerializer
    filterset_fields = ['is_headquarters', 'region_bloc__name']
    search_fields = ['city', 'country', 'name']

    @action(detail=False, methods=['get'])
    def nearby(self, request):
        """Offices within `radius_km` of a lat/lng point."""
        try:
            lat = float(request.query_params['lat'])
            lng = float(request.query_params['lng'])
            radius_km = float(request.query_params.get('radius_km', 500))
        except (KeyError, ValueError):
            return Response(
                {'detail': 'Provide numeric lat, lng (and optional radius_km).'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        origin = Point(lng, lat, srid=4326)
        qs = self.get_queryset().filter(location__distance_lte=(origin, D(km=radius_km)))
        return Response(self.get_serializer(qs, many=True).data)


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    pagination_class = None


class SectorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Sector.objects.all()
    serializer_class = SectorSerializer
    pagination_class = None


class ProjectCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProjectCategory.objects.annotate(project_count=Count('projects'))
    serializer_class = ProjectCategorySerializer
    pagination_class = None
    lookup_field = 'slug'


class RegionBlocViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RegionBloc.objects.all()
    serializer_class = RegionBlocSerializer
    pagination_class = None


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.select_related('sector', 'category').all()
    serializer_class = ProjectSerializer
    filterset_fields = ['status', 'is_featured', 'sector__title', 'category__slug']
    search_fields = ['title', 'client', 'location_name']

    @action(detail=False, methods=['get'])
    def featured(self, request):
        qs = self.get_queryset().filter(is_featured=True)[:6]
        return Response(self.get_serializer(qs, many=True).data)


class StaffViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StaffMember.objects.select_related('office').all()
    serializer_class = StaffMemberSerializer
    pagination_class = None
    filterset_fields = ['is_leadership', 'department', 'office__city']
    search_fields = ['name', 'role', 'department']


class StakeholderViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Stakeholder.objects.all()
    serializer_class = StakeholderSerializer
    pagination_class = None
    filterset_fields = ['stakeholder_type']
    search_fields = ['name', 'country']


class StatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Stat.objects.all()
    serializer_class = StatSerializer
    pagination_class = None


class DashboardView(APIView):
    """Single aggregated payload — one round-trip for the SPA home page."""

    def get(self, request):
        return Response({
            'stats': StatSerializer(Stat.objects.all(), many=True).data,
            'offices': OfficeSerializer(
                Office.objects.select_related('region_bloc').all(), many=True,
            ).data,
            'services': ServiceSerializer(Service.objects.all(), many=True).data,
            'sectors': SectorSerializer(Sector.objects.all(), many=True).data,
            'region_blocs': RegionBlocSerializer(RegionBloc.objects.all(), many=True).data,
            'categories': ProjectCategorySerializer(
                ProjectCategory.objects.annotate(project_count=Count('projects')), many=True,
            ).data,
            'featured_projects': ProjectSerializer(
                Project.objects.filter(is_featured=True).select_related('category', 'sector')[:6],
                many=True,
            ).data,
            'staff': StaffMemberSerializer(
                StaffMember.objects.select_related('office').all(), many=True,
            ).data,
            'stakeholders': StakeholderSerializer(Stakeholder.objects.all(), many=True).data,
        })


class ContactCreateView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
