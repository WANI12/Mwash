from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render
from .models import Customer, Location, WaterPoint


class MwashLoginView(LoginView):
    template_name = 'core/login.html'


class MwashLogoutView(LogoutView):
    next_page = 'login'


@login_required
def dashboard(request):
    customers = Customer.objects.count()
    locations = Location.objects.count()
    water_points = WaterPoint.objects.count()
    active_water_points = WaterPoint.objects.filter(status='operational').count()
    latest_locations = Location.objects.select_related('customer').order_by('-id')[:5]
    return render(request, 'core/dashboard.html', {
        'customers': customers,
        'locations': locations,
        'water_points': water_points,
        'active_water_points': active_water_points,
        'latest_locations': latest_locations,
    })
