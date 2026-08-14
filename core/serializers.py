"""
Serializers. Spatial fields are emitted as plain GeoJSON-style points:
    {"type": "Point", "coordinates": [lng, lat]}
which matches the frontend TypeScript types exactly.
"""
from rest_framework import serializers

from .models import (
    ContactMessage, Office, Project, ProjectCategory, RegionBloc,
    Sector, Service, StaffMember, Stakeholder, Stat,
)


def point_to_geojson(point):
    if not point:
        return None
    return {'type': 'Point', 'coordinates': [point.x, point.y]}


class RegionBlocSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegionBloc
        fields = ['id', 'name', 'full_name', 'description', 'member_states']


class OfficeSerializer(serializers.ModelSerializer):
    location = serializers.SerializerMethodField()
    region_bloc = serializers.SlugRelatedField(slug_field='name', read_only=True)

    class Meta:
        model = Office
        fields = [
            'id', 'name', 'city', 'country', 'country_code', 'flag_emoji',
            'is_headquarters', 'address', 'email', 'phone', 'region_bloc',
            'location',
        ]

    def get_location(self, obj):
        return point_to_geojson(obj.location)


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'title', 'description', 'icon', 'tags', 'order']


class SectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sector
        fields = ['id', 'title', 'description', 'icon', 'order']


class ProjectCategorySerializer(serializers.ModelSerializer):
    project_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = ProjectCategory
        fields = ['id', 'name', 'slug', 'color', 'icon', 'description', 'order', 'project_count']


class ProjectSerializer(serializers.ModelSerializer):
    location = serializers.SerializerMethodField()
    sector = serializers.SlugRelatedField(slug_field='title', read_only=True)
    category = ProjectCategorySerializer(read_only=True)

    class Meta:
        model = Project
        fields = [
            'id', 'title', 'client', 'description', 'location_name',
            'location', 'category', 'value_usd', 'currency', 'display_value',
            'duration_months', 'status', 'start_date', 'end_date',
            'image_url', 'is_featured', 'sector',
        ]

    def get_location(self, obj):
        return point_to_geojson(obj.location)


class StaffMemberSerializer(serializers.ModelSerializer):
    office = serializers.SerializerMethodField()

    class Meta:
        model = StaffMember
        fields = [
            'id', 'name', 'role', 'department', 'bio', 'photo_url',
            'email', 'linkedin', 'office', 'is_leadership', 'order',
        ]

    def get_office(self, obj):
        if not obj.office:
            return None
        return f'{obj.office.city}, {obj.office.country}'


class StakeholderSerializer(serializers.ModelSerializer):
    type_display = serializers.CharField(source='get_stakeholder_type_display', read_only=True)

    class Meta:
        model = Stakeholder
        fields = [
            'id', 'name', 'stakeholder_type', 'type_display', 'logo_url',
            'website', 'description', 'country', 'order',
        ]


class StatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stat
        fields = ['id', 'label', 'value', 'suffix', 'order']


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'organization', 'subject', 'message', 'created_at']
        read_only_fields = ['id', 'created_at']
