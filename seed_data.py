"""
Seed the database with Geo-Envi Solutions content.

Usage:
    python manage.py shell < seed_data.py

Idempotent: uses update_or_create on natural keys.
"""
from decimal import Decimal

from django.contrib.gis.geos import Point

from core.models import (
    Office, Project, ProjectCategory, RegionBloc, Sector, Service,
    StaffMember, Stakeholder, Stat,
)

# --- Regional blocs ----------------------------------------------------------
BLOCS = [
    {
        'name': 'IGAD',
        'full_name': 'Intergovernmental Authority on Development',
        'description': 'Horn of Africa climate resilience, early warning systems, and transboundary natural resource management.',
        'member_states': ['Djibouti', 'Eritrea', 'Ethiopia', 'Kenya', 'Somalia', 'South Sudan', 'Sudan', 'Uganda'],
    },
    {
        'name': 'ECOWAS',
        'full_name': 'Economic Community of West African States',
        'description': 'West African land governance, coastal zone monitoring, and regional environmental assessment programmes.',
        'member_states': ['Benin', 'Burkina Faso', 'Cabo Verde', "Côte d'Ivoire", 'Gambia', 'Ghana', 'Guinea', 'Guinea-Bissau', 'Liberia', 'Mali', 'Niger', 'Nigeria', 'Senegal', 'Sierra Leone', 'Togo'],
    },
    {
        'name': 'SADC',
        'full_name': 'Southern African Development Community',
        'description': 'Southern African landscape restoration, water resource mapping, and climate-smart agriculture analytics.',
        'member_states': ['Angola', 'Botswana', 'Comoros', 'DRC', 'Eswatini', 'Lesotho', 'Madagascar', 'Malawi', 'Mauritius', 'Mozambique', 'Namibia', 'Seychelles', 'South Africa', 'Tanzania', 'Zambia', 'Zimbabwe'],
    },
]

bloc_objs = {}
for b in BLOCS:
    bloc_objs[b['name']], _ = RegionBloc.objects.update_or_create(
        name=b['name'], defaults=b,
    )

# --- Offices -----------------------------------------------------------------
OFFICES = [
    {
        'name': 'Geo-Envi Solutions HQ', 'city': 'Nairobi', 'country': 'Kenya',
        'country_code': 'KE', 'flag_emoji': '🇰🇪', 'is_headquarters': True,
        'address': 'Upper Hill, Nairobi', 'email': 'info@geoenvis.org',
        'phone': '+254 20 000 0000', 'region_bloc': bloc_objs['IGAD'],
        'location': Point(36.8219, -1.2921, srid=4326),
    },
    {
        'name': 'Geo-Envi Windhoek Office', 'city': 'Windhoek', 'country': 'Namibia',
        'country_code': 'NA', 'flag_emoji': '🇳🇦', 'is_headquarters': False,
        'address': 'Klein Windhoek, Windhoek', 'email': 'namibia@geoenvis.org',
        'phone': '', 'region_bloc': bloc_objs['SADC'],
        'location': Point(17.0658, -22.5609, srid=4326),
    },
    {
        'name': 'Geo-Envi Kampala Office', 'city': 'Kampala', 'country': 'Uganda',
        'country_code': 'UG', 'flag_emoji': '🇺🇬', 'is_headquarters': False,
        'address': 'Kololo, Kampala', 'email': 'uganda@geoenvis.org',
        'phone': '', 'region_bloc': bloc_objs['IGAD'],
        'location': Point(32.5825, 0.3476, srid=4326),
    },
    {
        'name': 'Geo-Envi Lilongwe Office', 'city': 'Lilongwe', 'country': 'Malawi',
        'country_code': 'MW', 'flag_emoji': '🇲🇼', 'is_headquarters': False,
        'address': 'Area 47, Lilongwe', 'email': 'malawi@geoenvis.org',
        'phone': '', 'region_bloc': bloc_objs['SADC'],
        'location': Point(33.7741, -13.9626, srid=4326),
    },
    {
        'name': 'Geo-Envi Freetown Office', 'city': 'Freetown', 'country': 'Sierra Leone',
        'country_code': 'SL', 'flag_emoji': '🇸🇱', 'is_headquarters': False,
        'address': 'Aberdeen, Freetown', 'email': 'sierraleone@geoenvis.org',
        'phone': '', 'region_bloc': bloc_objs['ECOWAS'],
        'location': Point(-13.2317, 8.4657, srid=4326),
    },
]

for o in OFFICES:
    Office.objects.update_or_create(name=o['name'], defaults=o)

offices_by_city = {o.city: o for o in Office.objects.all()}

# --- Project categories ------------------------------------------------------
CATEGORIES = [
    {
        'name': 'Climate & Carbon', 'slug': 'climate-carbon', 'color': '#3db86a',
        'icon': 'cloud-sun',
        'description': 'GHG inventories, MRV systems, climate risk analysis, and UNFCCC reporting.',
        'order': 1,
    },
    {
        'name': 'Land & Geospatial', 'slug': 'land-geospatial', 'color': '#4f9dd8',
        'icon': 'map',
        'description': 'Land information systems, cadastral modernization, and spatial data infrastructure.',
        'order': 2,
    },
    {
        'name': 'Natural Resources', 'slug': 'natural-resources', 'color': '#d8a24f',
        'icon': 'trees',
        'description': 'Forestry, rangelands, biodiversity, and ecosystem restoration.',
        'order': 3,
    },
    {
        'name': 'Water & Environment', 'slug': 'water-environment', 'color': '#4fd8c8',
        'icon': 'waves',
        'description': 'Water resources, coastal zone management, and environmental assessment.',
        'order': 4,
    },
    {
        'name': 'Advisory & Capacity', 'slug': 'advisory-capacity', 'color': '#b06ee8',
        'icon': 'graduation-cap',
        'description': 'Institutional strengthening, technical training, and policy advisory.',
        'order': 5,
    },
]

cat_objs = {}
for c in CATEGORIES:
    cat_objs[c['slug']], _ = ProjectCategory.objects.update_or_create(
        slug=c['slug'], defaults=c,
    )

# --- Services ----------------------------------------------------------------
SERVICES = [
    {
        'title': 'Climate Modeling & Analysis', 'icon': 'cloud-sun',
        'description': 'Downscaled climate projections, GHG inventories, and scenario analysis supporting national communications to the UNFCCC.',
        'tags': ['GHG Inventories', 'UNFCCC', 'Scenario Analysis'], 'order': 1,
    },
    {
        'title': 'Landscape Restoration', 'icon': 'sprout',
        'description': 'Degradation mapping, restoration prioritization, and monitoring frameworks for large-scale ecosystem recovery programmes.',
        'tags': ['Degradation Mapping', 'Monitoring', 'AFR100'], 'order': 2,
    },
    {
        'title': 'Land Information Systems', 'icon': 'database',
        'description': 'Design and deployment of national land administration systems, cadastral databases, and tenure regularization platforms.',
        'tags': ['Cadastre', 'Land Tenure', 'LIS'], 'order': 3,
    },
    {
        'title': 'GIS & Remote Sensing', 'icon': 'satellite',
        'description': 'Earth observation pipelines, image classification, and spatial data infrastructure built on open standards.',
        'tags': ['Earth Observation', 'Sentinel', 'OGC'], 'order': 4,
    },
    {
        'title': 'Field Surveys & Data Collection', 'icon': 'clipboard-list',
        'description': 'Mobile data collection, household surveys, and ground-truthing campaigns with rigorous QA/QC workflows.',
        'tags': ['ODK', 'Household Surveys', 'QA/QC'], 'order': 5,
    },
    {
        'title': 'App & Platform Development', 'icon': 'code',
        'description': 'Custom geospatial web applications, dashboards, and decision-support tools for governments and enterprises.',
        'tags': ['Web GIS', 'Dashboards', 'APIs'], 'order': 6,
    },
    {
        'title': 'Capacity Building', 'icon': 'graduation-cap',
        'description': 'Institutional strengthening, technical training, and knowledge transfer programmes for sustainable adoption.',
        'tags': ['Training', 'Institutional Support', 'E-learning'], 'order': 7,
    },
    {
        'title': 'Environmental Assessment', 'icon': 'leaf',
        'description': 'Environmental and social impact assessments, strategic environmental assessments, and compliance monitoring.',
        'tags': ['ESIA', 'SEA', 'Compliance'], 'order': 8,
    },
    {
        'title': 'Planning & Analytics', 'icon': 'line-chart',
        'description': 'Spatial planning support, suitability analysis, and evidence-based policy analytics for resilient development.',
        'tags': ['Spatial Planning', 'Suitability', 'Policy'], 'order': 9,
    },
]

for s in SERVICES:
    Service.objects.update_or_create(title=s['title'], defaults=s)

# --- Sectors -----------------------------------------------------------------
SECTORS = [
    {'title': 'Agriculture', 'icon': 'wheat', 'description': 'Climate-smart agriculture, crop monitoring, and food security analytics.', 'order': 1},
    {'title': 'Natural Resources', 'icon': 'trees', 'description': 'Forest, water, and biodiversity inventory and management.', 'order': 2},
    {'title': 'Tourism', 'icon': 'camera', 'description': 'Protected-area planning and sustainable tourism development.', 'order': 3},
    {'title': 'Community Development', 'icon': 'users', 'description': 'Participatory mapping and community-driven development planning.', 'order': 4},
    {'title': 'Infrastructure', 'icon': 'building', 'description': 'Route selection, site suitability, and infrastructure corridor analysis.', 'order': 5},
    {'title': 'Climate & Energy', 'icon': 'zap', 'description': 'Renewable energy siting and climate risk screening.', 'order': 6},
    {'title': 'Carbon Accounting', 'icon': 'gauge', 'description': 'MRV systems, carbon stock assessment, and offset project support.', 'order': 7},
    {'title': 'Land Administration', 'icon': 'map', 'description': 'Cadastral modernization and land governance reform.', 'order': 8},
]

sector_objs = {}
for s in SECTORS:
    sector_objs[s['title']], _ = Sector.objects.update_or_create(
        title=s['title'], defaults=s,
    )

# --- Stats -------------------------------------------------------------------
STATS = [
    {'label': 'Countries Served', 'value': 44, 'suffix': '+', 'order': 1},
    {'label': 'Regional Offices', 'value': 5, 'suffix': '', 'order': 2},
    {'label': 'Regional Blocs', 'value': 3, 'suffix': '', 'order': 3},
]

for s in STATS:
    Stat.objects.update_or_create(label=s['label'], defaults=s)

# --- Staff -------------------------------------------------------------------
STAFF = [
    {
        'name': 'Dr. Amara Kipchoge', 'role': 'Managing Director', 'department': 'Executive',
        'bio': 'Geospatial scientist with 18+ years leading national land and climate information programmes across Sub-Saharan Africa.',
        'photo_url': '', 'email': 'amara@geoenvis.org', 'linkedin': '',
        'office': offices_by_city['Nairobi'], 'is_leadership': True, 'order': 1,
    },
    {
        'name': 'Eng. David Okonkwo', 'role': 'Head of Geospatial Services', 'department': 'Geospatial',
        'bio': 'Leads Earth observation and spatial data infrastructure delivery, from Sentinel pipelines to national SDI deployments.',
        'photo_url': '', 'email': 'david@geoenvis.org', 'linkedin': '',
        'office': offices_by_city['Nairobi'], 'is_leadership': True, 'order': 2,
    },
    {
        'name': 'Fatima Diallo', 'role': 'Climate Services Lead', 'department': 'Climate & Carbon',
        'bio': 'Coordinates GHG inventories and MRV systems for West African national communications and transparency frameworks.',
        'photo_url': '', 'email': 'fatima@geoenvis.org', 'linkedin': '',
        'office': offices_by_city['Freetown'], 'is_leadership': True, 'order': 3,
    },
    {
        'name': 'Naledi Mokoena', 'role': 'Land Administration Specialist', 'department': 'Land & Geospatial',
        'bio': 'Cadastral modernization and tenure regularization expert supporting land information system rollouts in the SADC region.',
        'photo_url': '', 'email': 'naledi@geoenvis.org', 'linkedin': '',
        'office': offices_by_city['Windhoek'], 'is_leadership': False, 'order': 4,
    },
    {
        'name': 'James Mwangi', 'role': 'Senior GIS Developer', 'department': 'Geospatial',
        'bio': 'Builds geospatial web platforms and decision-support dashboards on open-source stacks — GeoDjango, PostGIS, and Leaflet/Mapbox.',
        'photo_url': '', 'email': 'james@geoenvis.org', 'linkedin': '',
        'office': offices_by_city['Nairobi'], 'is_leadership': False, 'order': 5,
    },
    {
        'name': 'Grace Nakato', 'role': 'Capacity Building Manager', 'department': 'Advisory & Capacity',
        'bio': 'Designs institutional strengthening and technical training programmes for ministries and regional bodies across East Africa.',
        'photo_url': '', 'email': 'grace@geoenvis.org', 'linkedin': '',
        'office': offices_by_city['Kampala'], 'is_leadership': False, 'order': 6,
    },
]

for m in STAFF:
    StaffMember.objects.update_or_create(name=m['name'], defaults=m)

# --- Stakeholders -------------------------------------------------------------
STAKEHOLDERS = [
    {
        'name': 'UNDP', 'stakeholder_type': 'funder',
        'website': 'https://www.undp.org', 'country': 'Global',
        'description': 'United Nations Development Programme — funding partner for national communications, GHG inventories, and climate transparency programmes.',
        'order': 1,
    },
    {
        'name': 'World Bank', 'stakeholder_type': 'funder',
        'website': 'https://www.worldbank.org', 'country': 'Global',
        'description': 'Financing partner for land administration modernization and climate-smart investment operations.',
        'order': 2,
    },
    {
        'name': 'African Development Bank', 'stakeholder_type': 'funder',
        'website': 'https://www.afdb.org', 'country': "Côte d'Ivoire",
        'description': 'Regional development finance partner supporting climate resilience and natural resource programmes.',
        'order': 3,
    },
    {
        'name': 'GIZ', 'stakeholder_type': 'partner',
        'website': 'https://www.giz.de', 'country': 'Germany',
        'description': 'Deutsche Gesellschaft für Internationale Zusammenarbeit — implementing partner on landscape restoration and land governance.',
        'order': 4,
    },
    {
        'name': 'UNEP', 'stakeholder_type': 'partner',
        'website': 'https://www.unep.org', 'country': 'Kenya',
        'description': 'United Nations Environment Programme — technical partner on environmental assessment and ecosystem monitoring.',
        'order': 5,
    },
    {
        'name': 'FAO', 'stakeholder_type': 'partner',
        'website': 'https://www.fao.org', 'country': 'Italy',
        'description': 'Food and Agriculture Organization — collaboration on land tenure data and agricultural monitoring.',
        'order': 6,
    },
    {
        'name': 'IGAD Secretariat', 'stakeholder_type': 'partner',
        'website': 'https://igad.int', 'country': 'Djibouti',
        'description': 'Regional bloc partner for Horn of Africa climate resilience and land governance capacity programmes.',
        'order': 7,
    },
    {
        'name': 'Ministry of Lands, Kenya', 'stakeholder_type': 'government',
        'website': '', 'country': 'Kenya',
        'description': 'Government client for the national land information management system digitization programme.',
        'order': 8,
    },
]

for s in STAKEHOLDERS:
    Stakeholder.objects.update_or_create(name=s['name'], defaults=s)

# --- Projects ----------------------------------------------------------------
PROJECTS = [
    {
        'title': 'Ethiopia Second National Communication to the UNFCCC',
        'client': 'UNDP',
        'description': 'Led the greenhouse gas inventory and mitigation analysis chapters, coordinating sectoral working groups across energy, agriculture, LULUCF, and waste to deliver Ethiopia\'s Second National Communication.',
        'location_name': 'Addis Ababa, Ethiopia',
        'location': Point(38.7578, 9.0054, srid=4326),
        'category': cat_objs['climate-carbon'],
        'value_usd': Decimal('336000.00'), 'display_value': '$336,000',
        'duration_months': 24, 'status': 'completed',
        'image_url': 'https://images.unsplash.com/photo-1500382017468-9049fed747ef?q=80&w=1200&auto=format&fit=crop',
        'is_featured': True, 'sector': sector_objs['Climate & Energy'],
    },
    {
        'title': 'Somalia National GHG Inventory & MRV System',
        'client': 'UNDP',
        'description': 'Developed Somalia\'s national greenhouse gas inventory and established a measurement, reporting, and verification framework to underpin future climate reporting obligations.',
        'location_name': 'Mogadishu, Somalia',
        'location': Point(45.3182, 2.0469, srid=4326),
        'category': cat_objs['climate-carbon'],
        'value_usd': Decimal('281750.00'), 'display_value': '$281,750',
        'duration_months': 18, 'status': 'completed',
        'image_url': 'https://images.unsplash.com/photo-1509316785289-025f5b846b35?q=80&w=1200&auto=format&fit=crop',
        'is_featured': True, 'sector': sector_objs['Carbon Accounting'],
    },
    {
        'title': 'Kenya National Land Information Management System',
        'client': 'Ministry of Lands, Kenya',
        'description': 'Design and implementation support for a national land information system digitizing cadastral records, streamlining title registration, and enabling interoperable land data services.',
        'location_name': 'Nairobi, Kenya',
        'location': Point(36.8219, -1.2921, srid=4326),
        'category': cat_objs['land-geospatial'],
        'value_usd': None, 'display_value': '',
        'duration_months': 36, 'status': 'ongoing',
        'image_url': 'https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?q=80&w=1200&auto=format&fit=crop',
        'is_featured': True, 'sector': sector_objs['Land Administration'],
    },
    {
        'title': 'Namibia Landscape Restoration Prioritization',
        'client': 'GIZ',
        'description': 'Mapped degradation hotspots and produced restoration opportunity assessments for communal rangelands, combining Sentinel-2 time series with participatory field verification.',
        'location_name': 'Windhoek, Namibia',
        'location': Point(17.0658, -22.5609, srid=4326),
        'category': cat_objs['natural-resources'],
        'value_usd': Decimal('195000.00'), 'display_value': '$195,000',
        'duration_months': 14, 'status': 'completed',
        'image_url': 'https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?q=80&w=1200&auto=format&fit=crop',
        'is_featured': False, 'sector': sector_objs['Natural Resources'],
    },
    {
        'title': 'Uganda Climate Risk & Vulnerability Atlas',
        'client': 'UNDP',
        'description': 'Produced a district-level climate risk and vulnerability atlas integrating exposure, sensitivity, and adaptive capacity indicators to guide adaptation investment.',
        'location_name': 'Kampala, Uganda',
        'location': Point(32.5825, 0.3476, srid=4326),
        'category': cat_objs['climate-carbon'],
        'value_usd': Decimal('240000.00'), 'display_value': '$240,000',
        'duration_months': 20, 'status': 'ongoing',
        'image_url': 'https://images.unsplash.com/photo-1469474968028-56623f02e42e?q=80&w=1200&auto=format&fit=crop',
        'is_featured': False, 'sector': sector_objs['Climate & Energy'],
    },
    {
        'title': 'Sierra Leone Coastal Zone Management & ESIA Support',
        'client': 'Government of Sierra Leone',
        'description': 'Coastal erosion mapping, marine spatial planning inputs, and environmental and social impact assessment support for priority infrastructure along the Freetown peninsula.',
        'location_name': 'Freetown, Sierra Leone',
        'location': Point(-13.2317, 8.4657, srid=4326),
        'category': cat_objs['water-environment'],
        'value_usd': Decimal('310000.00'), 'display_value': '$310,000',
        'duration_months': 22, 'status': 'ongoing',
        'image_url': 'https://images.unsplash.com/photo-1505118380757-91f5f5632de0?q=80&w=1200&auto=format&fit=crop',
        'is_featured': False, 'sector': sector_objs['Infrastructure'],
    },
    {
        'title': 'IGAD Regional Land Governance Capacity Programme',
        'client': 'IGAD Secretariat',
        'description': 'Regional training and institutional strengthening programme on land governance, geospatial data standards, and cross-border natural resource information sharing.',
        'location_name': 'Djibouti City, Djibouti',
        'location': Point(43.1456, 11.5890, srid=4326),
        'category': cat_objs['advisory-capacity'],
        'value_usd': Decimal('175000.00'), 'display_value': '$175,000',
        'duration_months': 16, 'status': 'completed',
        'image_url': 'https://images.unsplash.com/photo-1521737711867-e3b97375f902?q=80&w=1200&auto=format&fit=crop',
        'is_featured': False, 'sector': sector_objs['Community Development'],
    },
]

for p in PROJECTS:
    Project.objects.update_or_create(title=p['title'], defaults=p)

print('Seed complete:')
print(f'  Blocs:        {RegionBloc.objects.count()}')
print(f'  Offices:      {Office.objects.count()}')
print(f'  Categories:   {ProjectCategory.objects.count()}')
print(f'  Services:     {Service.objects.count()}')
print(f'  Sectors:      {Sector.objects.count()}')
print(f'  Stats:        {Stat.objects.count()}')
print(f'  Staff:        {StaffMember.objects.count()}')
print(f'  Stakeholders: {Stakeholder.objects.count()}')
print(f'  Projects:     {Project.objects.count()}')
