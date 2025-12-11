from django.urls import path
from company.api.views import companylist, create_company, update_company, delete_company, company_detail

urlpatterns = [
     path('', companylist),
     path('create', create_company),
     path('update/<int:id>', update_company),
     path('delete/<int:id>', delete_company),
     path('<int:pk>',company_detail, name="company-detail")

]

