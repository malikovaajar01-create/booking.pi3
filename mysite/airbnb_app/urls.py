from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import (
    UserProfileListAPIView, UserProfileDetailAPIView, CityViewSet,
    ReviewView, BookingViewSet, PropertyListAPIView,
    PropertyDetailAPIView, RulesViewSet, ReviewEditView,
    PropertyCreateView, UserRegisterView, UserLoginView, LogoutView
)

router = SimpleRouter()
router.register(r'city', CityViewSet, basename='city')
router.register(r'booking', BookingViewSet, basename='booking')
router.register(r'rules', RulesViewSet, basename='rules')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', UserRegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail'),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
]