# Views = > APIView = > GenericAPIView

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from company.models import Company
from parking.api.serializer import (CompanyAreaMemebershipSerializer,
                                    CompanyAreaSerializer,
                                    ParkingAreaPlanSerializer,
                                    VechileSerializer)
from parking.api.services import (APIServices, IscompnayOwner,
                                  IsParkingMemeber, IsSuperAdmin)
from parking.models import AreaMembership, CompanyArea, Vechile
from drf_spectacular.utils import extend_schema


class CompanyAreaView(GenericAPIView):
    # permission_classes = [IsAuthenticated]

    @extend_schema(
        responses={201: CompanyAreaSerializer},
    )
    def get(self, request, *args, **kwargs):
        data = CompanyArea.objects.all()
        serializer = CompanyAreaSerializer(data, many=True)
        return Response({
            "message":"Company Area Fetch Successfully",
            "data":serializer.data
        },status.HTTP_200_OK)


class CompanyAresPostView(GenericAPIView):
    permission_classes = [IsAuthenticated, IscompnayOwner]

    @extend_schema(
        request=CompanyAreaSerializer,
        responses={201: CompanyAreaSerializer},
    )
    def post(self, request, *args, **kwargs):
        data = request.data
        serialzier = CompanyAreaSerializer(data=data)
        if serialzier.is_valid():
            serialzier.save()
            return Response({
                "message":"CompanyArea created successfully",
                "data":serialzier.data
            },status.HTTP_201_CREATED)
        return Response(serialzier.errors, status.HTTP_422_UNPROCESSABLE_ENTITY)


class CompnayUpdateDeleteView(GenericAPIView):
    serializer_class = CompanyAreaSerializer
    permission_classes =[IsAuthenticated, IscompnayOwner]

    def put(self, request, company_id,company_area_id):
        data = request.data
        companyarea = get_object_or_404(CompanyArea, pk=company_area_id)
        # companyarea = CompanyArea.objects.get(pk=company_area_id)
        serialzier = CompanyAreaSerializer(data=data, instance=companyarea)

        if serialzier.is_valid():
            if companyarea.company.id != request.data['company']:
                return APIServices.error_log(self, "You cannot change the company",status.HTTP_422_UNPROCESSABLE_ENTITY)
            serialzier.save()
            return Response({
                "message":"CompanyArea updated successfully",
                "data":serialzier.data
            },status.HTTP_200_OK)
        return Response(serialzier.errors, status.HTTP_422_UNPROCESSABLE_ENTITY)





class CompanyAresMemebershipPostView(GenericAPIView):
    permission_classes = [IsAuthenticated, IscompnayOwner|IsParkingMemeber]

    def post(self, request,company_id,  *args, **kwargs):

        data = request.data
        company = Company.objects.get(id=company_id)
        if company.owner.id == data.get('user'):
            return Response({
                "message":"Owner cannot be the member"
            }, status.HTTP_401_UNAUTHORIZED)
        serialzier = CompanyAreaMemebershipSerializer(data=data)
        if serialzier.is_valid():
            serialzier.save()
            return Response({
                "message":"Company Memebership created successfully",
                "data":serialzier.data
            },status.HTTP_201_CREATED)
        return Response(serialzier.errors, status.HTTP_422_UNPROCESSABLE_ENTITY)

class CompanyAreaMembershipView(GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        data = AreaMembership.objects.all()
        serializer = CompanyAreaMembershipView(data, many = True)
        return Response({
            "message":"Company Area Fetch Successfully",
            "data":serializer.data
        },status.HTTP_200_OK)



class VechileView(GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        data = Vechile.objects.all()
        serializer = VechileSerializer(data, many = True)
        return Response({
            "Message":"Vechiles Fetch Sucessfully",
            "data":serializer.data
        },status.HTTP_201_CREATED)

class VechilePostView(GenericAPIView):
    permission_classes = [IsAuthenticated, IsSuperAdmin]

    def post(self,request):
        data = request.data
        serializer = VechileSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message":"Vechile added Sucessfully",
                "data":serializer.data,
            },status.HTTP_201_CREATED)
        return Response(serializer.errors,status.HTTP_422_UNPROCESSABLE_ENTITY)


# NOTE: only superuser can edit the update
class VechileUpdateView(GenericAPIView):
    permission_classes = [IsAuthenticated , IsSuperAdmin ]

    def put(self,request,vechile_id):
        data = request.data
        vechile = get_object_or_404(Vechile,id = vechile_id)
        serializer = VechileSerializer(data=data, instance = vechile)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message":"Vechile Updated Sucessfully",
                "warning":"Vechile name can be mismatch with pervious data",
                "data":serializer.data
            },status.HTTP_200_OK)

        return Response(serializer.errors,status.HTTP_422_UNPROCESSABLE_ENTITY)



class AresRatePlanPostView(GenericAPIView):
    permission_classes = [IsAuthenticated, IscompnayOwner|IsParkingMemeber]

    def post(self, request,company_id,  *args, **kwargs):

        data = request.data
        serialzier = ParkingAreaPlanSerializer(data=data)
        if serialzier.is_valid():
            plan = serialzier.save()
            plan.remaining_space = request.data['no_of_space']
            plan.save()
            return Response({
                "message":"Area plan rate added successfully",
                "data":serialzier.data
            },status.HTTP_201_CREATED)
        return Response(serialzier.errors, status.HTTP_422_UNPROCESSABLE_ENTITY)


