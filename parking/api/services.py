from rest_framework.permissions import BasePermission
from rest_framework.response import Response

from parking.api.serializer import CompanyAreaSerializer
from parking.models import Company, AreaMembership, Role
from django.contrib.auth.models import User


class IscompnayOwner(BasePermission):
    message = "You are not the owner of this compnay"


    def has_permission(self, request, view):
        company_id = view.kwargs.get('company_id')
        company_area = view.kwargs.get('company_area_id')
        if  company_id:
            company = Company.objects.filter(id =company_id , owner=request.user)
            if company:
                return True
        return False



class APIServices():
    def success_log(self, messsage, data,status_code): # type: ignore
        return Response({
            "messsage":messsage,
            "data":data
        },status_code) # type: ignore

    def error_log(self,error,status_code): # type: ignore
        return Response({
            "error":error,
        },status_code) # type: ignore


class IsParkingMemeber(BasePermission):

    def has_permission(self, request, view):
        company_id = view.kwargs.get('company_id')
        request.user
        area_membership = AreaMembership.objects.filter(
            area__company__id = company_id,
            user=request.user,
            role=Role.MANAGER
        )
        if area_membership:
            return True
        return False

class IsSuperAdmin(BasePermission):

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_superuser)

