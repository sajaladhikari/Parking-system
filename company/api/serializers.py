from rest_framework import serializers
from company.models import Company
from datetime import datetime


class CompanySerializer(serializers.ModelSerializer):
    address = serializers.CharField(required=True, allow_blank=False, allow_null=False)
    class Meta:
        model = Company
        fields = '__all__'

    def to_representation(self, instance):
        # request = self.context.get('request')

        data =  super().to_representation(instance)
        data['time']=str(datetime.now())
        data['owner']=instance.owner.username

        # data['url']=f'{request.build_absolute_uri(instance.id)}'
        return data



class CompanyHyperSerialzier(serializers.HyperlinkedModelSerializer):
    # pk = serializers.IntegerField()
    class Meta:
        model = Company
        fields = ['id','url','name']


