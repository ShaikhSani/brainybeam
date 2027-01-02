from django.shortcuts import render
from farmers.models import FarmerEnterprise


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def shop(request):
    return render(request, 'shop.html')


def product_origin(request):
    return render(request, 'product_origin.html')


def farmer_enterprises(request):

    farmers = FarmerEnterprise.objects.filter(
        is_approved=True
    )

    return render(
        request,
        'farmer_enterprises.html',
        {'farmers': farmers}
    )


def contact(request):
    return render(request, 'contact.html')


def delivery(request):
    return render(request, 'delivery.html')