from django.contrib import admin
from django.contrib.gis.admin import GISModelAdmin

from .models import (
    ContactMessage, Office, Project, ProjectCategory, RegionBloc,
    Sector, Service, StaffMember, Stakeholder, Stat,
)


@admin.register(Office)
class OfficeAdmin(GISModelAdmin):
    list_display = ('city', 'country', 'is_headquarters', 'region_bloc')
    list_filter = ('is_headquarters', 'region_bloc')
    search_fields = ('city', 'country', 'name')


@admin.register(Project)
class ProjectAdmin(GISModelAdmin):
    list_display = ('title', 'client', 'category', 'location_name', 'status', 'is_featured', 'display_value')
    list_filter = ('status', 'is_featured', 'category', 'sector')
    search_fields = ('title', 'client', 'location_name')


@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color', 'order')
    list_editable = ('color', 'order')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'department', 'office', 'is_leadership', 'order')
    list_filter = ('is_leadership', 'department', 'office')
    list_editable = ('order',)
    search_fields = ('name', 'role')


@admin.register(Stakeholder)
class StakeholderAdmin(admin.ModelAdmin):
    list_display = ('name', 'stakeholder_type', 'country', 'order')
    list_filter = ('stakeholder_type',)
    list_editable = ('order',)
    search_fields = ('name', 'country')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'order')
    list_editable = ('order',)


@admin.register(Sector)
class SectorAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'order')
    list_editable = ('order',)


@admin.register(RegionBloc)
class RegionBlocAdmin(admin.ModelAdmin):
    list_display = ('name', 'full_name')


@admin.register(Stat)
class StatAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'suffix', 'order')
    list_editable = ('order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'is_read', 'created_at')
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject')
    readonly_fields = ('created_at',)
