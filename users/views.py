from django.http import HttpResponse
from django.shortcuts import render


def profile_mock(request):
    """Mock profile view"""
    return HttpResponse("Profile")
