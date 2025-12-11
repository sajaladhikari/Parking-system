from django.contrib import admin

from parking.models import (AreaMembership, BookParking, CompanyArea,
                            ParkingRatePlan, Vechile)

# Register your models here.

@admin.register(CompanyArea)
class CompanyAreaAdmin(admin.ModelAdmin):
    list_display = ['id','company', 'name','rating', 'company__owner']


@admin.register(AreaMembership)
class AreaMembershipadmin(admin.ModelAdmin):
    list_display = ['user','area','role']


@admin.register(Vechile)
class Vechileadmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(ParkingRatePlan)
class ParkingRatePlanAdmin(admin.ModelAdmin):
    list_display = [
        'company',
        'area',
        'vehicle',
        'no_of_space',
        'price',
        'remaining_space'
    ]
    # readonly_fields =['remaining_space']

@admin.register(BookParking)
class BookParkingAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'area',
        'status',
        'total_amount',
        'vehicle_number'
    ]
