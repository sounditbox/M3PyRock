from django.http import HttpResponse
from django.shortcuts import render


def cart_mock(request):
    """Mock cart view"""
    return HttpResponse("Cart")