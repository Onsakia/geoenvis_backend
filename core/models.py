"""
Core models for Geo-Envi Solutions International.

Spatial fields use GeoDjango PointField (SRID 4326, WGS84).
Offices use geography=True so distance queries (nearby endpoint) are
computed in meters on the spheroid.
"""
from django.contrib.gis.db import models as gis_models
from django.db import models


class RegionBloc(models.Model):
    """Regional economic bloc (IGAD, ECOWAS, SADC, ...)."""
    name = models.CharField(max_length=50)
    full_name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    member_states = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Office(models.Model):
    """Physical office location."""
    name = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    country_code = models.CharField(max_length=2, blank=True)
    flag_emoji = models.CharField(max_length=8, blank=True)
    is_headquarters = models.BooleanField(default=False)
    address = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    region_bloc = models.ForeignKey(
        RegionBloc, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='offices',
    )
    location = gis_models.PointField(geography=True, srid=4326)

    class Meta:
        ordering = ['-is_headquarters', 'city']

    def __str__(self):
        return f'{self.city}, {self.country}'


class Service(models.Model):
    """A capability / service offering."""
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(max_length=50, blank=True, help_text='Lucide icon key, e.g. "satellite"')
    tags = models.JSONField(default=list, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class Sector(models.Model):
    """Industry sector served."""
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class ProjectCategory(models.Model):
    """
    Flexible classification for projects. Admins can add/rename/recolor
    categories at any time — the map legend and marker colors derive
    from these records automatically.
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    color = models.CharField(
        max_length=7, default='#2d9d5a',
        help_text='Hex color used for map markers and legend, e.g. #3db86a',
    )
    icon = models.CharField(max_length=50, blank=True, help_text='Lucide icon key')
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Project categories'

    def __str__(self):
        return self.name


class Project(models.Model):
    """Delivered or in-flight engagement."""
    class Status(models.TextChoices):
        COMPLETED = 'completed', 'Completed'
        ONGOING = 'ongoing', 'Ongoing'
        PIPELINE = 'pipeline', 'Pipeline'

    title = models.CharField(max_length=255)
    client = models.CharField(max_length=150)
    description = models.TextField()
    location_name = models.CharField(max_length=150)
    location = gis_models.PointField(srid=4326, null=True, blank=True)
    category = models.ForeignKey(
        ProjectCategory, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='projects',
    )
    value_usd = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    currency = models.CharField(max_length=8, default='USD')
    display_value = models.CharField(max_length=50, blank=True, help_text='Human readable, e.g. "$336,000"')
    duration_months = models.PositiveIntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.COMPLETED)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    image_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    sector = models.ForeignKey(
        Sector, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='projects',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_featured', '-created_at']

    def __str__(self):
        return self.title


class StaffMember(models.Model):
    """Team member shown in the frontend Team section."""
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=150)
    department = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    photo_url = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    linkedin = models.URLField(blank=True)
    office = models.ForeignKey(
        Office, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='staff',
    )
    is_leadership = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-is_leadership', 'order', 'name']

    def __str__(self):
        return f'{self.name} — {self.role}'


class Stakeholder(models.Model):
    """Client, funder, or partner organization shown in the frontend."""
    class Type(models.TextChoices):
        FUNDER = 'funder', 'Funder'
        PARTNER = 'partner', 'Implementing Partner'
        CLIENT = 'client', 'Client'
        GOVERNMENT = 'government', 'Government'
        NGO = 'ngo', 'NGO / Civil Society'
        ACADEMIC = 'academic', 'Academic / Research'

    name = models.CharField(max_length=150)
    stakeholder_type = models.CharField(max_length=20, choices=Type.choices, default=Type.PARTNER)
    logo_url = models.URLField(blank=True)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    country = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Stat(models.Model):
    """Homepage statistic, e.g. "44+ countries"."""
    label = models.CharField(max_length=100)
    value = models.PositiveIntegerField()
    suffix = models.CharField(max_length=10, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.value}{self.suffix} {self.label}'


class ContactMessage(models.Model):
    """Inbound message from the contact form."""
    name = models.CharField(max_length=150)
    email = models.EmailField()
    organization = models.CharField(max_length=150, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.subject} — {self.name}'
