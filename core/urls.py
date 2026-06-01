from django.urls import path
from .views import MwashLoginView, MwashLogoutView, dashboard

urlpatterns = [
    path('login/', MwashLoginView.as_view(), name='login'),
    path('logout/', MwashLogoutView.as_view(), name='logout'),
    path('', dashboard, name='dashboard'),
]
