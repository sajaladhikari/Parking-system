from django.urls import path
from parking.api.views import CompanyAreaView, CompanyAresPostView, CompnayUpdateDeleteView, CompanyAresMemebershipPostView,VechileView,VechilePostView,VechileUpdateView,AresRatePlanPostView


urlpatterns = [
    path('company-area', CompanyAreaView.as_view()),
    path('company-area-post', CompanyAresPostView.as_view()),
    path('company-area-action/<int:company_id>/data/<int:company_area_id>', CompnayUpdateDeleteView.as_view()),
    path('area-membership/<int:company_id>', CompanyAresMemebershipPostView.as_view()),
    path('vechile',VechileView.as_view()),
    path('vechile-post',VechilePostView.as_view()),
    path('vechile-update/<int:vechile_id>',VechileUpdateView.as_view()),
    path('area-plan-rate/<int:company_id>', AresRatePlanPostView.as_view()),

]

