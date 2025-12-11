from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from parking.models import (BookingStatus, BookParking, CompanyArea,
                            ParkingRatePlan, Vechile)
from promocode.models import Promocode
from rating.models import Rating

class BookParkingSerializer(serializers.ModelSerializer):
    per_hour_price = serializers.IntegerField(read_only=True)
    time_in = serializers.DateTimeField(read_only=True)
    time_out = serializers.DateTimeField(read_only=True)
    total_time = serializers.IntegerField(read_only=True)
    status = serializers.CharField(read_only=True)
    amount = serializers.FloatField(read_only=True)
    discount_amount = serializers.FloatField(read_only=True)
    total_amount = serializers.FloatField(read_only=True)
    is_promocode_used = serializers.BooleanField(read_only=True)
    vehicle_number = serializers.CharField(required=True, allow_blank=False, allow_null=False)
    area = serializers.PrimaryKeyRelatedField(queryset=CompanyArea.objects.all(), required=True)
    vehicle = serializers.PrimaryKeyRelatedField(queryset=Vechile.objects.all(), required=True)


    class Meta:
        model = BookParking
        fields = '__all__'

    # def validate(self, attrs):
    #     return super().validate(attrs)

    def validate_area(self, area):
        vechile = self.initial_data.get('vehicle')
        data = ParkingRatePlan.objects.filter(
            area =area,
            vehicle_id = vechile
        )

        if data.first().remaining_space == 0:
            raise ValidationError("There is no space left for parking")

        if data:
            return area
        raise ValidationError("You cannot book this vechile in this area")

    def validate_promocode(self, promocode):
        data = Promocode.objects.filter(
            area = self.initial_data.get("area"),
            name = promocode
        )
        if data:
            return promocode
        raise ValidationError("Promocode doesnot exists")

    def validate_vehicle_number(self, vehicle_number):
        parking = BookParking.objects.filter(
            area = self.initial_data.get('area'),
            vehicle_number=vehicle_number,
        ).exclude(
            status = BookingStatus.COMPLETED
        )
        if parking:
            raise ValidationError(f'{vehicle_number} vehicle_number  already at parking area')
        return vehicle_number



class UpdateBookingSerializer(serializers.ModelSerializer):
    status = serializers.IntegerField(required=True)
    payment_type = serializers.IntegerField(required=True)
    class Meta:
        model = BookParking
        fields = ['status','payment_type']


class RatingSerialzier(serializers.ModelSerializer):
    booking = serializers.PrimaryKeyRelatedField(queryset = BookParking.objects.all())
    class Meta:
        model = Rating
        fields = ['booking','rating','message']
