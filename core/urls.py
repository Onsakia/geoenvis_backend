from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ContactCreateView, DashboardView, OfficeViewSet, ProjectCategoryViewSet,
    ProjectViewSet, RegionBlocViewSet, SectorViewSet, ServiceViewSet,
    StaffViewSet, StakeholderViewSet, StatViewSet,
)

router = DefaultRouter()
router.register('offices', OfficeViewSet, basename='office')
router.register('services', ServiceViewSet, basename='service')
router.register('sectors', SectorViewSet, basename='sector')
router.register('categories', ProjectCategoryViewSet, basename='category')
router.register('region-blocs', RegionBlocViewSet, basename='region-bloc')
router.register('projects', ProjectViewSet, basename='project')
router.register('staff', StaffViewSet, basename='staff')
router.register('stakeholders', StakeholderViewSet, basename='stakeholder')
router.register('stats', StatViewSet, basename='stat')

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('contact/', ContactCreateView.as_view(), name='contact'),
]
