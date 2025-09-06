from django.urls import path
from .views import (
    RegisterView, PatientListCreateView, PatientDetailView,
    DoctorListCreateView, DoctorDetailView,
    PatientDoctorMappingListCreateView, PatientDoctorMappingDetailView,
    HomeView, RegisterTemplateView, LoginTemplateView, LogoutTemplateView
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
   
    #AuthAPIs
    path('api/auth/register/', RegisterView.as_view(), name='api_register'),
    path('api/auth/login/', TokenObtainPairView.as_view(), name='api_login'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='api_token_refresh'),


    #PatientAPIs
    path('api/patients/', PatientListCreateView.as_view(), name='api_patients_list_create'),
    path('api/patients/<int:pk>/', PatientDetailView.as_view(), name='api_patient_detail'),

    #DoctorAPIs
    path('api/doctors/', DoctorListCreateView.as_view(), name='api_doctors_list_create'),
    path('api/doctors/<int:pk>/', DoctorDetailView.as_view(), name='api_doctor_detail'),

    #Mapping APIs
    path('api/mappings/', PatientDoctorMappingListCreateView.as_view(), name='api_mapping_list_create'),
    path('api/mappings/<int:pk>/', PatientDoctorMappingDetailView.as_view(), name='api_mapping_detail'),

    #Template Views/just a dummy thing 
    path('', HomeView.as_view(), name='home_template'), 
    path('register/', RegisterTemplateView.as_view(), name='register_template'),  # template registration page
    path('login/', LoginTemplateView.as_view(), name='login_template'),  # template login page
    path('logout/', LogoutTemplateView.as_view(), name='logout_template'),  # template logout page
]
